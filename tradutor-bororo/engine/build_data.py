# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Monta os dados do protótipo a partir de uma cópia fixa do Bororo-Corpus.

Saídas em data/:
  version.json      commit do corpus usado
  heldout_test.jsonl / heldout_dev.jsonl   frases gold separadas para avaliação
  suspeitas.tsv     frases gold com tradução possivelmente trocada (fora do teste)
  memory.jsonl      pares Bororo–Português para consulta (sem teste/dev)
  lexicon.json      forma -> análises (lema, UPOS, Morph) e definições do dicionário

Uso: python build_data.py --repo ../repo [--seed 13] [--n-test 200] [--n-dev 100]
"""
import argparse
import collections
import csv
import json
import random
import re
import subprocess
from pathlib import Path

from common import DATA, group_of, norm, read_conllu, read_jsonl, words, write_jsonl

BIBLICAL = {"Bakaru Maiwu", "1 Reis", "1 Samuel", "2 Reis", "2 Samuel", "Josué",
            "Juízes", "1–2 Crônicas", "Jonas", "Esdras", "Rute", "Ester",
            "Cântico dos Cânticos", "Ageu", "Judite"}


def suspicious(sent):
    """Heurísticas para tradução trocada ou desalinhada. Devolve lista de motivos."""
    bor, por = sent["meta"]["text"], sent["meta"]["text_por"]
    reasons = []
    nb, np_ = len(words(bor)), len(words(por))
    if nb >= 3 and (np_ / nb < 0.5 or np_ / nb > 5):
        reasons.append(f"razao_tamanho={np_}/{nb}")
    pnorm = norm(por)
    for t in sent["tokens"]:
        if t["upos"] == "PROPN" and t["lemma"].lower() not in ("boe",):
            stem = norm(t["form"])[:4]
            if len(stem) >= 4 and stem not in pnorm:
                reasons.append(f"nome_ausente={t['form']}")
    return reasons


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--seed", type=int, default=13)
    ap.add_argument("--n-test", type=int, default=200)
    ap.add_argument("--n-dev", type=int, default=100)
    ap.add_argument("--keep-heldout", help="pasta com heldout_*.jsonl anteriores: mantém os mesmos sent_id")
    args = ap.parse_args()
    repo = args.repo.rstrip("/")
    DATA.mkdir(exist_ok=True)

    commit = subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    full = read_conllu(f"{repo}/CorBo/Corpus_Files/CorBo.conllu")
    gold = read_conllu(f"{repo}/CorBo/Corpus_Files/splits/CorBo.gold.conllu")

    # 1. Candidatas ao teste: gold com tradução, sem suspeita, 3 a 40 palavras.
    seen, cands, susp = collections.Counter(), [], []
    for s in full:
        if s["meta"].get("text"):
            seen[norm(s["meta"]["text"])] += 1
    for s in gold:
        m = s["meta"]
        if not m.get("text") or not m.get("text_por"):
            continue
        r = suspicious(s)
        if r:
            susp.append((m.get("sent_id", ""), m["text"], m["text_por"], "; ".join(r)))
        if any(x.startswith("razao_tamanho") for x in r):
            continue  # nome ausente é só aviso (ex.: Pemo = 'Deus')
        n = len(words(m["text"]))
        if 3 <= n <= 40:
            cands.append(s)
    uniq = {}
    for s in cands:
        uniq.setdefault(norm(s["meta"]["text"]), s)
    cands = list(uniq.values())

    # 2. Amostra estratificada por grupo de proveniência.
    rng = random.Random(args.seed)
    by_group = collections.defaultdict(list)
    for s in cands:
        by_group[group_of(s["meta"].get("sent_id", ""))].append(s)
    total = args.n_test + args.n_dev
    picked = []
    for g, items in sorted(by_group.items()):
        rng.shuffle(items)
        k = round(total * len(items) / len(cands))
        picked.extend(items[:k])
    rest = [s for s in cands if s not in picked]
    rng.shuffle(rest)
    picked.extend(rest[:max(0, total - len(picked))])
    rng.shuffle(picked)
    picked = picked[:total]
    dev, test = picked[:args.n_dev], picked[args.n_dev:]
    changes = []
    if args.keep_heldout:
        # Mesmas frases da versão anterior, com texto e tradução do corpus atual.
        by_id = {s["meta"].get("sent_id"): s for s in full}
        gold_ids_now = {s["meta"].get("sent_id") for s in gold}
        def keep(split):
            out = []
            for r in read_jsonl(Path(args.keep_heldout) / f"heldout_{split}.jsonl"):
                s = by_id.get(r["sent_id"])
                if s is None or not s["meta"].get("text_por"):
                    changes.append((split, r["sent_id"], "sumiu do corpus ou sem tradução", r["bororo"], "", r["portuguese"], ""))
                    continue
                m = s["meta"]
                if m["text"] != r["bororo"] or m["text_por"] != r["portuguese"]:
                    changes.append((split, r["sent_id"], "texto ou tradução mudou",
                                    r["bororo"], m["text"], r["portuguese"], m["text_por"]))
                if r["sent_id"] not in gold_ids_now:
                    changes.append((split, r["sent_id"], "não está mais no gold", r["bororo"], m["text"], r["portuguese"], m["text_por"]))
                out.append(s)
            return out
        test, dev = keep("test"), keep("dev")
        picked = test + dev

    def row(s):
        m = s["meta"]
        return {"sent_id": m.get("sent_id", ""), "group": group_of(m.get("sent_id", "")),
                "bororo": m["text"], "portuguese": m["text_por"]}
    with open(DATA / "heldout_mudancas.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["conjunto", "sent_id", "mudanca", "bororo_antes", "bororo_agora", "traducao_antes", "traducao_agora"])
        w.writerows(changes)
    write_jsonl(DATA / "heldout_test.jsonl", [row(s) for s in test])
    write_jsonl(DATA / "heldout_dev.jsonl", [row(s) for s in dev])
    held = {norm(s["meta"]["text"]) for s in picked}
    held_long = [h for h in held if len(h.split()) >= 4]

    held_cat = [h.replace(" ", "") for h in held_long]

    def leaks(bor):
        nb = norm(bor)
        if nb in held:
            return True
        padded = f" {nb} "
        if any(f" {h} " in padded for h in held_long):
            return True
        cat = nb.replace(" ", "")  # pega diferenças de espaço (boegedoji × boegedo ji)
        return any(h in cat for h in held_cat)

    with open(DATA / "suspeitas.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["sent_id", "bororo", "portugues", "motivo", "decisao"])
        for r in susp:
            w.writerow(list(r) + [""])

    # 3. Memória de tradução: CoNLL-U (todas as camadas) + TSV paralelo.
    memory, mem_seen = [], set()

    def add(bor, por, source, unit):
        key = norm(bor)
        if not key or key in mem_seen or leaks(bor):
            return False
        mem_seen.add(key)
        memory.append({"bororo": bor, "portuguese": por, "source": source, "unit": unit})
        return True

    dropped = 0
    held_ids = {s["meta"].get("sent_id") for s in picked}
    for s in full:
        m = s["meta"]
        if m.get("text") and m.get("text_por") and m.get("sent_id") not in held_ids:
            if not add(m["text"], m["text_por"], "conllu:" + m.get("sent_id", ""), "frase"):
                dropped += 1
    tsv_counts = collections.Counter()
    with open(f"{repo}/docs/downloads/corbo-parallel.tsv", encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if not r["bororo"].strip() or not r["portuguese"].strip():
                continue
            src = f"tsv:{r['id']}|{r['collection']}|{r['status']}"
            bs, ps = split_sentences(r["bororo"]), split_sentences(r["portuguese"])
            if len(bs) == len(ps) and len(bs) > 1:
                for b, p in zip(bs, ps):
                    tsv_counts["frase"] += add(b, p, src, "frase")
            else:
                tsv_counts["unidade"] += add(r["bororo"], r["portuguese"], src, "unidade")
    write_jsonl(DATA / "memory.jsonl", memory)

    # 4. Léxico: análises do CoNLL-U (sem as frases separadas) + dicionário público.
    ana = collections.defaultdict(collections.Counter)
    for s in full:
        if s["meta"].get("sent_id") in held_ids:
            continue
        for t in s["tokens"]:
            if t["upos"] == "PUNCT":
                continue
            ana[t["form"].lower()][(t["lemma"], t["upos"], t["misc"].get("Morph", ""),
                                    "" if t["feats"] == "_" else t["feats"])] += 1
    dic = collections.defaultdict(list)
    for e in json.load(open(f"{repo}/docs/data/dicionario-bororo-publico.json"))["entries"]:
        d = (e.get("definition") or "").strip()
        if d:
            dic[e["entry"].lower()].append({"pos": e.get("pos", ""), "def": d})
    # Ligações forma -> verbete feitas no painel lexical do site (só o campo dict).
    panel = collections.defaultdict(set)
    import glob
    for f in glob.glob(f"{repo}/docs/data/lexicon/*.json"):
        if f.endswith("index.json"):
            continue
        for form, v in json.load(open(f)).items():
            for d in v.get("dict") or []:
                panel[form.lower()].add(d["entry"].lower())
    lexicon = {"analyses": {f: [[l, u, m, ft, n] for (l, u, m, ft), n in c.most_common(4)]
                            for f, c in ana.items()},
               "dictionary": dic,
               "form_to_entries": {f: sorted(e) for f, e in panel.items()}}
    json.dump(lexicon, open(DATA / "lexicon.json", "w"), ensure_ascii=False)

    info = {"corpus_commit": commit, "seed": args.seed,
            "gold_with_por": sum(1 for s in gold if s["meta"].get("text_por")),
            "suspeitas": len(susp), "candidatas": len(cands),
            "test": len(test), "dev": len(dev), "heldout_mudancas": len(changes),
            "test_groups": collections.Counter(r["group"] for r in map(row, test)),
            "memory": len(memory), "memory_from_tsv": tsv_counts,
            "conllu_dropped_dup_or_leak": dropped,
            "lexicon_forms": len(ana), "dictionary_entries": len(dic),
            "panel_links": len(panel)}
    json.dump(info, open(DATA / "version.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
