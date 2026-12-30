# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Mede o que o contexto oferece ao modelo, sem chamar modelo nenhum.

oraculo@k   chrF médio (por frase) do melhor dos k exemplos recuperados
cob_dic     fração das palavras de conteúdo da referência presentes nas definições do dicionário
cob_ex      idem, nas traduções dos exemplos
cob_total   idem, no contexto inteiro (o que o modelo pode "copiar")

Uso: python diagnose.py --split dev [--memory memory_filtrada] [--k 8]
"""
import argparse
import json

import sacrebleu

from common import DATA, norm, read_jsonl
from translate import Resources, build_prompt

STOP = set(("a o e de que do da em um uma para com os as no na se por eu ele ela não ao "
            "dos das isso assim aí então ai mas me te lhe nos vos eles elas meu minha seu sua "
            "foi era é está estava vai vou").split())


def content(text):
    return {w[:5] for w in norm(text).split() if w not in STOP and len(w) > 2}


def run(res, rows, k):
    o1 = ok = cd = ce = ct = 0
    n_ref = 0
    for r in rows:
        sims = res.similar(r["bororo"], k=k)
        scores = [sacrebleu.sentence_chrf(m["portuguese"], [r["portuguese"]]).score for _, m in sims]
        o1 += scores[0] if scores else 0
        ok += max(scores) if scores else 0
        ref = content(r["portuguese"])
        if not ref:
            continue
        n_ref += 1
        prompt = build_prompt(res, r["bororo"])
        words_part = prompt.split("## Palavras da frase")[1].split("## Exemplos")[0]
        ex_part = prompt.split("## Exemplos parecidos")[1].split("## Frase")[0]
        cd += len(ref & content(words_part)) / len(ref)
        ce += len(ref & content(ex_part)) / len(ref)
        ct += len(ref & (content(words_part) | content(ex_part))) / len(ref)
    n = len(rows)
    return {"oraculo@1": round(o1 / n, 1), f"oraculo@{k}": round(ok / n, 1),
            "cob_dic": round(100 * cd / n_ref, 1), "cob_ex": round(100 * ce / n_ref, 1),
            "cob_total": round(100 * ct / n_ref, 1)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev")
    ap.add_argument("--memory", default="memory_filtrada")
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--mode", default="cover", choices=["char", "hybrid", "cover"])
    a = ap.parse_args()
    res = Resources(a.memory)
    res.mode = a.mode
    print(a.memory, a.mode, json.dumps(run(res, read_jsonl(DATA / f"heldout_{a.split}.jsonl"), a.k)))
