# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Gera variantes filtradas da memória de tradução.

memory_filtrada.jsonl: sem pares marcados por desalinhamento provável ou razão de tamanho,
                       e sem as frases não gold dos documentos marcados como deslocados
memory_restrita.jsonl: filtrada e sem nenhuma frase de sent_id numérico que não seja gold
"""
import csv
import sys

from common import DATA, group_of, read_conllu, read_jsonl, words, write_jsonl


def bad_ratio(m):
    nb, np_ = len(words(m["bororo"])), len(words(m["portuguese"]))
    if nb == 0:
        return True
    if nb <= 2:
        return np_ > 8
    return not (0.4 <= np_ / nb <= 4)


def main(repo):
    flagged = {r["sent_id"] for r in csv.DictReader(
        open(DATA / "desalinhamento_provavel.tsv", encoding="utf-8"), delimiter="\t")}
    shifted_docs = {r["documento"] for r in csv.DictReader(
        open(DATA / "desalinhamento_documentos.tsv", encoding="utf-8"), delimiter="\t") if r["marca"]}
    gold_ids = {s["meta"].get("sent_id") for s in
                read_conllu(f"{repo}/CorBo/Corpus_Files/splits/CorBo.gold.conllu")}
    mem = read_jsonl(DATA / "memory.jsonl")
    def in_shifted_doc(m):
        if not m["source"].startswith("conllu:"):
            return False
        sid = m["source"][7:]
        return sid.split("-")[0] in shifted_docs and sid not in gold_ids

    filt = [m for m in mem if not bad_ratio(m) and not in_shifted_doc(m)
            and not (m["source"].startswith("conllu:") and m["source"][7:] in flagged)]
    restr = [m for m in filt if not (m["source"].startswith("conllu:")
             and group_of(m["source"][7:]) == "num" and m["source"][7:] not in gold_ids)]
    write_jsonl(DATA / "memory_filtrada.jsonl", filt)
    write_jsonl(DATA / "memory_restrita.jsonl", restr)
    print(f"completa {len(mem)}  filtrada {len(filt)}  restrita {len(restr)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../repo")
