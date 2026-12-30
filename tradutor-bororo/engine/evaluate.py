# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Avalia traduções com chrF e BLEU (sacrebleu) e grava uma planilha para leitura.

Uso: python evaluate.py --split dev out/pred_dev_tm.jsonl [outros...]
"""
import argparse
import csv
import json

import sacrebleu

from common import DATA, OUT, read_jsonl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "test"], required=True)
    ap.add_argument("preds", nargs="+")
    args = ap.parse_args()
    gold = {r["sent_id"]: r for r in read_jsonl(DATA / f"heldout_{args.split}.jsonl")}
    table, cols = {}, {}
    for p in args.preds:
        name = p.split("pred_")[-1].replace(".jsonl", "")
        hyps = {r["sent_id"]: r["hyp"] for r in read_jsonl(p)}
        ids = [i for i in gold if i in hyps]
        refs = [gold[i]["portuguese"] for i in ids]
        hy = [hyps[i] for i in ids]
        chrf = sacrebleu.corpus_chrf(hy, [refs], word_order=2).score
        bleu = sacrebleu.corpus_bleu(hy, [refs]).score
        table[name] = {"n": len(ids), "chrF++": round(chrf, 1), "BLEU": round(bleu, 1)}
        cols[name] = hyps
        print(f"{name:40s} n={len(ids):4d}  chrF++={chrf:5.1f}  BLEU={bleu:5.1f}")
    out = OUT / f"avaliacao_{args.split}.tsv"
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["sent_id", "bororo", "referencia"] + list(cols))
        for i, r in gold.items():
            w.writerow([i, r["bororo"], r["portuguese"]] + [cols[c].get(i, "") for c in cols])
    json.dump(table, open(OUT / f"scores_{args.split}.json", "w"), ensure_ascii=False, indent=1)
    print(f"planilha: {out}")


if __name__ == "__main__":
    main()
