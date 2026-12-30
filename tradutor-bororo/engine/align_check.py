# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Marca frases cuja tradução parece pertencer à linha vizinha (desalinhamento).

Para cada par, conta as palavras Bororo cujas glosas (dicionário + glosas aprendidas
do corpus) aparecem na tradução, e compara com as traduções das linhas vizinhas
(anterior e seguinte, até 2 linhas). Depois resume por documento (prefixo numérico
do sent_id): documentos em que muitas linhas preferem a vizinha estão deslocados.

Saídas (para revisão manual; não alteram o corpus):
  data/desalinhamento_provavel.tsv   frase a frase, com a tradução vizinha sugerida
  data/desalinhamento_documentos.tsv  resumo por documento
"""
import collections
import csv
import re
import sys

from common import DATA, group_of, norm, read_conllu, words
from translate import FUNCTION_UPOS, Resources

STOP = set("a o e de que do da em um uma para com os as no na se por eu ele ela "
           "não ao dos das isso assim aí então".split())


def doc_of(sent_id):
    m = re.match(r"^(\d+)-\d+", sent_id)
    return m.group(1) if m else None


def main(repo):
    res = Resources("memory")
    sents = [s for s in read_conllu(f"{repo}/CorBo/Corpus_Files/CorBo.conllu")
             if s["meta"].get("text") and s["meta"].get("text_por")]
    cache = {}

    def glosses(w):
        if w not in cache:
            info = res.lookup(w)
            ws = set()
            if not (info["analyses"] and info["analyses"][0][1] in FUNCTION_UPOS):
                for d in info["defs"]:
                    ws |= {x[:6] for x in norm(d["def"]).split() if x not in STOP and len(x) > 2}
                ws |= {x[0][:6] for x in info.get("learned", [])}
            cache[w] = ws
        return cache[w]

    def score(b, p):
        pw = {x[:6] for x in norm(p).split() if x not in STOP and len(x) > 2}
        return sum(1 for w in words(b) if glosses(w) & pw)

    rows, per_doc = [], collections.defaultdict(collections.Counter)
    for i, s in enumerate(sents):
        sid = s["meta"].get("sent_id", "")
        b = s["meta"]["text"]
        same = score(b, s["meta"]["text_por"])
        best, best_off = same, 0
        for off in (-1, 1, -2, 2):
            j = i + off
            if 0 <= j < len(sents) and doc_of(sents[j]["meta"].get("sent_id", "")) == doc_of(sid):
                sc = score(b, sents[j]["meta"]["text_por"])
                if sc > best:
                    best, best_off = sc, off
        d = doc_of(sid)
        margin = best - same
        if d and max(same, best) >= 1:
            per_doc[d]["avaliadas"] += 1
            if best_off and margin >= 2:
                per_doc[d]["para_tras" if best_off < 0 else "para_frente"] += 1
        # O ruído (frases vizinhas com o mesmo assunto) é simétrico; o deslocamento
        # real do corpus vai para trás (a tradução certa está numa linha anterior).
        if best_off and best >= 2 and ((best_off < 0 and margin >= 2) or margin >= 3):
            alt = sents[i + best_off]
            rows.append([sid, group_of(sid), b, s["meta"]["text_por"], best_off,
                         alt["meta"]["text_por"], same, best, ""])
    with open(DATA / "desalinhamento_provavel.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["sent_id", "grupo", "bororo", "traducao_atual", "deslocamento",
                    "traducao_vizinha", "pontos_atual", "pontos_vizinha", "decisao"])
        w.writerows(rows)
    docs = []
    for d, c in per_doc.items():
        back, fwd = c["para_tras"], c["para_frente"]
        mark = "deslocado" if back >= 3 and back >= 2 * (fwd + 1) else ""
        docs.append([d, c["avaliadas"], back, fwd, mark])
    docs.sort(key=lambda x: (-x[2], x[3]))
    with open(DATA / "desalinhamento_documentos.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["documento", "frases_avaliadas", "tradução_atrás", "tradução_à_frente", "marca"])
        w.writerows(docs)
    n_doc = sum(1 for x in docs if x[4])
    print(f"{len(rows)} frases marcadas; {n_doc} de {len(docs)} documentos numéricos marcados como deslocados")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../repo")
