# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Funções comuns do protótipo de tradutor Bororo–Português (CorBo)."""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "out"


def read_conllu(path):
    """Lê um CoNLL-U e devolve uma lista de sentenças (dict com meta e tokens)."""
    sents = []
    meta, toks = {}, []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line:
                if toks or meta:
                    sents.append({"meta": meta, "tokens": toks})
                meta, toks = {}, []
                continue
            if line.startswith("#"):
                m = re.match(r"#\s*([^=]+?)\s*=\s*(.*)$", line)
                if m and m.group(1) not in meta:
                    meta[m.group(1)] = m.group(2).strip()
                continue
            cols = line.split("\t")
            if len(cols) != 10 or not cols[0].isdigit():
                continue
            misc = {}
            for item in cols[9].split("|"):
                if "=" in item:
                    k, v = item.split("=", 1)
                    misc[k] = v
            toks.append({
                "id": int(cols[0]), "form": cols[1], "lemma": cols[2],
                "upos": cols[3], "feats": cols[5], "head": cols[6],
                "deprel": cols[7], "misc": misc,
            })
    if toks or meta:
        sents.append({"meta": meta, "tokens": toks})
    return sents


def norm(text):
    """Normaliza para comparar textos: minúsculas, sem acentos nem pontuação."""
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def words(text):
    return re.findall(r"\w+", text, flags=re.UNICODE)


def group_of(sent_id):
    """Grupo de proveniência a partir do sent_id (dic, boe_ero, numérico...)."""
    g = re.sub(r"[-_.]?\d+([-_.]\d+)*[a-z]?#?$", "", sent_id)
    return g or "num"


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def read_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(x) for x in fh if x.strip()]
