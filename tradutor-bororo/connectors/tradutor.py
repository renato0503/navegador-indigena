"""Gera o pacote de traducao assistida Bororo a partir do motor tradutor_bororo.

Entradas fixadas: revisao 96bd2b47fd1e4abb10004e7581880afa86a87be9 do CorBo
(LanguageStructure/Bororo-Corpus) e commit 04d8e8b do motor privado
(LanguageStructure/tradutor_bororo). O pacote gerado fica apenas no repositorio
privado e nao contem a obra restrita Pao Kurirewu Bataru.

Uso: python connectors/tradutor.py --repo C:/caminho/Bororo-Corpus
"""
import argparse
import collections
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "services/tradutor-bororo"
DEST = ROOT / "language-packs/bor/translator.json"
ENGINE_COMMIT = "04d8e8b10ad14d0ad2e015f77d75c659d450954f"
ENGINE_REPO = "https://github.com/LanguageStructure/tradutor_bororo"
CORPUS_REV = "96bd2b47fd1e4abb10004e7581880afa86a87be9"
CORPUS_REPO = "https://github.com/LanguageStructure/Bororo-Corpus"
INPUTS_SHA256 = "edb00b1102dcd026bcd4363771bcfef675e3b62816a37a96cc5fb8a61ee8404e"
CREDIT = "Fabrício Ferraz Gerardi · CorBo — Corpus da Língua Bororo · DOI 10.5281/zenodo.12110451"
RESTRICTED = re.compile(r"pao[\W_]*kurirewu[\W_]*bataru", re.I)


def is_restricted(text):
    plain = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    return RESTRICTED.search(plain) is not None


def norm(text):
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def input_files(repo):
    """Arquivos do CorBo lidos pelo motor, em ordem fixa."""
    rels = [
        "CorBo/Corpus_Files/CorBo.conllu",
        "CorBo/Corpus_Files/splits/CorBo.gold.conllu",
        "docs/downloads/corbo-parallel.tsv",
        "docs/data/dicionario-bororo-publico.json",
    ]
    lexicon = sorted(os.path.relpath(p, repo).replace("\\", "/")
                     for p in glob.glob(str(repo / "docs/data/lexicon/*.json"))
                     if os.path.basename(p) != "index.json")
    return rels + lexicon


def verify_inputs(repo):
    try:
        head = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError) as err:
        raise ValueError(f"Repositório do CorBo inválido ou sem git: {err}") from err
    if head != CORPUS_REV:
        raise ValueError("Revisão do CorBo diverge da fixada.")
    digest = hashlib.sha256()
    for rel in input_files(repo):
        path = repo / rel
        if not path.is_file():
            raise ValueError("Arquivo de entrada ausente: " + rel)
        digest.update(rel.encode("utf-8"))
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    if digest.hexdigest() != INPUTS_SHA256:
        raise ValueError("SHA-256 das entradas diverge do fixado.")


def classify_domain(source, bororo, by_id, by_bo, tsv_domains):
    """Dominio editorial (school/documentary/botany/narratives/biblical) ou None."""
    if source.startswith("tsv:"):
        row_id = source[4:].split("|")[0]
        row = by_id.get(row_id)
        if row:
            return row.get("domain")
        parts = source[4:].split("|")
        return tsv_domains.get(parts[1] if len(parts) > 1 else "")
    if not source.startswith("conllu:"):
        return None
    row = by_bo.get(norm(bororo))
    if row and row.get("domain"):
        return row["domain"]
    sent_id = source[7:]
    if sent_id.startswith("NT-"):
        return "biblical"
    if sent_id.startswith("boe_ero"):
        return "school"
    if re.match(r"^(nonato2008|AdugoBiri|Jussila|criação|ritual-onca)", sent_id):
        return "narratives"
    return None


def engine_env():
    env = dict(os.environ)
    env["PYTHONHASHSEED"] = "0"
    return env


def run_engine(repo):
    data = ENGINE / "data"
    keep = ["--keep-heldout", "data"] if (data / "heldout_test.jsonl").exists() else []
    steps = [
        ["build_data.py", "--repo", str(repo), *keep],
        ["learn_lexicon.py", "--memory", "memory"],
        ["align_check.py", str(repo)],
        ["clean_memory.py", str(repo)],
        ["learn_lexicon.py", "--memory", "memory_filtrada"],
    ]
    for step in steps:
        subprocess.run([sys.executable, *step], cwd=ENGINE, env=engine_env(), check=True)


def read_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def compact(repo):
    data = ENGINE / "data"
    parallel = json.loads((ROOT / "language-packs/bor/parallel.json").read_text(encoding="utf-8"))["rows"]
    by_id = {row["id"]: row for row in parallel}
    by_bo = {}
    for row in parallel:
        by_bo.setdefault(norm(row["bo"]), row)
    tsv_domains = {row["collection"]: row["domain"] for row in parallel}
    rows = []
    for item in read_jsonl(data / "memory_filtrada.jsonl"):
        if is_restricted(item["bororo"] + " " + item["source"]):
            continue
        domain = classify_domain(item["source"], item["bororo"], by_id, by_bo, tsv_domains)
        rows.append([item["bororo"], item["portuguese"], item["source"], item["unit"], domain])
    lexicon = json.loads((data / "lexicon.json").read_text(encoding="utf-8"))
    glosses = json.loads((data / "learned_glosses.json").read_text(encoding="utf-8"))
    version = json.loads((data / "version.json").read_text(encoding="utf-8"))
    return {
        "version": 1,
        "language": "bor",
        "engine": {"name": "tradutor_bororo", "repository": ENGINE_REPO,
                   "commit": ENGINE_COMMIT, "license": "AGPL-3.0-or-later"},
        "source": {"corpus_repository": CORPUS_REPO, "corpus_revision": CORPUS_REV,
                   "inputs_sha256": INPUTS_SHA256, "memory": "memory_filtrada",
                   "corpus_version": version},
        "credit": CREDIT,
        "license": "CC-BY-4.0",
        "counts": {"rows": len(rows), "analyses": len(lexicon["analyses"]),
                   "dictionary": len(lexicon["dictionary"]), "links": len(lexicon["form_to_entries"]),
                   "glosses": len(glosses)},
        "rows": rows,
        "analyses": lexicon["analyses"],
        "dictionary": lexicon["dictionary"],
        "links": lexicon["form_to_entries"],
        "glosses": glosses,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True, help="cópia local do Bororo-Corpus na revisão fixada")
    parser.add_argument("--skip-engine", action="store_true", help="reaproveita data/ já gerada pelo motor")
    args = parser.parse_args()
    verify_inputs(args.repo)
    if not args.skip_engine:
        run_engine(args.repo)
    payload = compact(args.repo)
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=DEST.parent, delete=False) as tmp:
        tmp.write(text)
    os.replace(tmp.name, DEST)
    print(f"{DEST.relative_to(ROOT)}: {len(text.encode('utf-8'))} bytes; {payload['counts']}")


if __name__ == "__main__":
    main()
