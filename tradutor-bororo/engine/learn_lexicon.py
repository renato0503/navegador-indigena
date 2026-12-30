# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Aprende glosas do corpus paralelo: para cada lema (e forma) Bororo, as palavras
portuguesas que mais coocorrem com ele nas traduções (coeficiente de Dice).

Treina só na memória de consulta (as frases de teste e dev ficam de fora).
Saída: data/learned_glosses.json  {chave: [[palavra, dice, contagem], ...]}
Chaves: "L:<lema>" e "F:<forma>".

Uso: python learn_lexicon.py [--memory memory_filtrada] [--min-pair 2]
"""
import argparse
import collections
import json

from common import DATA, norm, read_jsonl, words

STOP = set(("a o e de que do da em um uma para com os as no na se por eu ele ela não ao "
            "dos das isso assim aí então ai mas me te lhe nos vos eles elas meu minha seu sua "
            "foi era é está estava vai vou ja já lá aqui mesmo também muito disse falou "
            "teu tua nosso nossa seus suas dele dela deles delas quando como mais").split())


def pt_tokens(text):
    out = {}
    for w in norm(text).split():
        if w in STOP or len(w) < 3 or w.isdigit():
            continue
        out.setdefault(w[:6], w)  # agrupa variações pelo início da palavra
    return out


def bor_keys(text, analyses):
    keys = set()
    for w in words(text):
        f = w.lower()
        keys.add("F:" + f)
        a = analyses.get(f)
        if a:
            keys.add("L:" + a[0][0].lower())
    return keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--memory", default="memory_filtrada")
    ap.add_argument("--min-pair", type=int, default=2)
    ap.add_argument("--top", type=int, default=6)
    a = ap.parse_args()
    analyses = json.load(open(DATA / "lexicon.json"))["analyses"]
    cb, cp, cbp = collections.Counter(), collections.Counter(), collections.Counter()
    surface = collections.defaultdict(collections.Counter)
    n = 0
    for m in read_jsonl(DATA / f"{a.memory}.jsonl"):
        if len(words(m["bororo"])) > 40:
            continue  # parágrafos longos: coocorrência muito difusa
        bk = bor_keys(m["bororo"], analyses)
        pt = pt_tokens(m["portuguese"])
        if not bk or not pt:
            continue
        n += 1
        cb.update(bk)
        cp.update(pt.keys())
        for stem, w in pt.items():
            surface[stem][w] += 1
        for b in bk:
            for stem in pt:
                cbp[(b, stem)] += 1
    by_b = collections.defaultdict(list)
    for (b, stem), c in cbp.items():
        if c < a.min_pair:
            continue
        dice = 2 * c / (cb[b] + cp[stem])
        by_b[b].append((surface[stem].most_common(1)[0][0], round(dice, 3), c))
    out = {b: sorted(v, key=lambda x: -x[1])[: a.top] for b, v in by_b.items()}
    json.dump(out, open(DATA / "learned_glosses.json", "w"), ensure_ascii=False)
    print(f"{n} pares usados; {len(out)} chaves com glosa")
    for k in ["L:maku", "L:aregodu", "L:kudu", "L:nudu", "L:kigi", "L:paga", "L:karo", "F:biakure"]:
        print(k, out.get(k, [])[:4])


if __name__ == "__main__":
    main()
