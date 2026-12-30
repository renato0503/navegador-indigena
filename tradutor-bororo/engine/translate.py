# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Fabrício Ferraz Gerardi
"""Tradução Bororo -> Português com consulta ao corpus (protótipo).

Sistemas:
  tm     memória de tradução: devolve o português do exemplo mais parecido
  gloss  glosa palavra por palavra a partir do dicionário
  prompt monta, para cada frase, o contexto (léxico + exemplos + notas) para um
         modelo de linguagem; com --llm anthropic chama a API (precisa de
         ANTHROPIC_API_KEY); com --llm manual só grava os prompts em out/prompts/

Uso:
  python translate.py --split dev --system tm
  python translate.py --split dev --system prompt --llm manual
  python translate.py --split dev --system prompt --llm anthropic --model claude-sonnet-5-5
  python translate.py --text "Ure ikie maku inai."
"""
import argparse
import json
import os
import re
import sys

from sklearn.feature_extraction.text import TfidfVectorizer

from common import DATA, OUT, norm, read_jsonl, words, write_jsonl

FUNCTION_UPOS = {"ADP", "PRON", "DET", "CCONJ", "SCONJ", "AUX", "PART", "PUNCT"}
GRAMMAR_POS = {"SUF", "POSP", "PRON", "PRCL", "DEM", "CONJ", "NUM"}


class Resources:
    def __init__(self, memory="memory_filtrada"):
        self.memory = read_jsonl(DATA / f"{memory}.jsonl")
        lex = json.load(open(DATA / "lexicon.json"))
        self.analyses = lex["analyses"]
        self.dic = lex["dictionary"]
        self.f2e = lex["form_to_entries"]
        lg = DATA / "learned_glosses.json"
        self.learned = json.load(open(lg)) if lg.exists() else {}
        self.vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5),
                                   sublinear_tf=True, min_df=1)
        self.X = self.vec.fit_transform([norm(m["bororo"]) for m in self.memory])
        # Segunda representação: sequência de lemas (forma desconhecida = ela mesma)
        self.lvec = TfidfVectorizer(analyzer=str.split, sublinear_tf=True)
        self.L = self.lvec.fit_transform([self.lemmas(m["bororo"]) for m in self.memory])
        self.mem_lemmas = [set(self.lemmas(m["bororo"]).split()) for m in self.memory]
        self.mode = "cover"
        self.w_char, self.lam = 0.8, 0.6
        self.lemma_index = {}
        for i, ls in enumerate(self.mem_lemmas):
            for l in ls:
                self.lemma_index.setdefault(l, []).append(i)
        self.index = {}
        for i, m in enumerate(self.memory):
            for w in set(norm(m["bororo"]).split()):
                self.index.setdefault(w, []).append(i)
        self.notes = open(os.path.join(os.path.dirname(__file__), "grammar_notes.md"),
                          encoding="utf-8").read()
        morph = []
        for k, es in sorted(self.dic.items()):
            for e in es:
                if e["pos"] in GRAMMAR_POS:
                    morph.append(f"  {k} ({e['pos']}): {e['def'][:80]}")
        self.notes += "\n- Morfemas e palavras gramaticais do dicionário:\n" + "\n".join(morph)

    def lemmas(self, text):
        out = []
        for w in words(text):
            a = self.analyses.get(w.lower())
            out.append((a[0][0] if a else w).lower())
        return " ".join(out)

    # --- busca ---------------------------------------------------------------
    def similar(self, text, k=8, prefer_sentences=True, mode=None):
        """mode: 'char' (n-gramas de caracteres), 'hybrid' (caracteres + lemas) ou
        'cover' (híbrido, escolhendo exemplos que cubram palavras ainda não cobertas)."""
        mode = mode or self.mode
        q = self.vec.transform([norm(text)])
        sims = (self.X @ q.T).toarray().ravel()
        if mode in ("hybrid", "cover"):
            ql = self.lvec.transform([self.lemmas(text)])
            sims = self.w_char * sims + (1 - self.w_char) * (self.L @ ql.T).toarray().ravel()
        order = [i for i in sims.argsort()[::-1][: k * 8]
                 if not (prefer_sentences and self.memory[i]["unit"] != "frase"
                         and len(words(self.memory[i]["bororo"])) > 40)]
        if mode != "cover":
            return [(float(sims[i]), self.memory[i]) for i in order[:k]]
        need = set(self.lemmas(text).split())
        covered, out, pool = set(), [], list(order[: k * 5])
        while pool and len(out) < k:
            def gain(i):
                new = (self.mem_lemmas[i] & need) - covered
                return sims[i] + self.lam * len(new) / max(1, len(need))
            best = max(pool, key=gain)
            pool.remove(best)
            covered |= self.mem_lemmas[best] & need
            out.append((float(sims[best]), self.memory[best]))
        return out

    def with_word(self, w, k=2, exclude=(), by_lemma=False):
        """Exemplos curtos que contêm a forma w (ou, com by_lemma, o lema dela)."""
        if by_lemma:
            ids = self.lemma_index.get(self.lemmas(w), [])
        else:
            ids = self.index.get(norm(w), [])
        ids = sorted(ids, key=lambda i: len(self.memory[i]["bororo"]))
        out = [self.memory[i] for i in ids if self.memory[i]["bororo"] not in exclude]
        return out[:k]

    # --- léxico ---------------------------------------------------------------
    def entries(self, key):
        key = key.lower()
        cands = [key, re.sub(r"\s*\(.*?\)", "", key), re.sub(r"\s*\d+$", "", key)]
        seen, out = set(), []
        for c in cands:
            for e in self.dic.get(c.strip(), []):
                t = (e["pos"], e["def"])
                if t not in seen:
                    seen.add(t)
                    out.append(e)
        return out

    def lookup(self, form):
        f = form.lower()
        info = {"form": form, "analyses": self.analyses.get(f, [])[:2], "defs": []}
        keys = [f] + self.f2e.get(f, []) + [a[0] for a in info["analyses"]]
        seen = set()
        for k in keys:
            for e in self.entries(k):
                t = (k, e["def"])
                if t not in seen:
                    seen.add(t)
                    info["defs"].append({"entry": k, "pos": e["pos"], "def": e["def"]})
        # glosas aprendidas do corpus paralelo (pela forma; senão pelo lema)
        lg = self.learned.get("F:" + f) or []
        if info["analyses"]:
            lg = lg + [x for x in self.learned.get("L:" + info["analyses"][0][0].lower(), [])
                       if x[0] not in {y[0] for y in lg}]
        # sentidos do dicionário: primeiro os que batem com o uso no corpus
        used = {x[0][:6] for x in lg}
        info["defs"].sort(key=lambda d: -len({w[:6] for w in norm(d["def"]).split()} & used))
        info["defs"] = info["defs"][:4]
        func = info["analyses"] and info["analyses"][0][1] in FUNCTION_UPOS
        info["learned"] = [] if func else [x for x in lg if x[1] >= 0.08 and x[2] >= 2][:5]
        if not info["analyses"] and not info["defs"]:
            # forma desconhecida: verbetes contidos na forma (≥3 letras), mais longos primeiro
            nf = norm(f)
            subs = sorted({k for k in self.dic if len(k) >= 3 and k.isalpha() and k in nf},
                          key=len, reverse=True)[:3]
            info["partial"] = [{"entry": k, "def": self.dic[k][0]["def"]} for k in subs]
        return info


# --- sistemas ----------------------------------------------------------------
def sys_tm(res, text):
    sims = res.similar(text, k=1)
    return sims[0][1]["portuguese"] if sims else ""


def sys_gloss(res, text):
    out = []
    for w in words(text):
        info = res.lookup(w)
        if info["defs"]:
            out.append(re.split(r"[,;]", info["defs"][0]["def"])[0].strip())
        else:
            out.append(w)
    return " ".join(out)


def build_prompt(res, text):
    sims = res.similar(text, k=8)
    lines = ["Você traduz do Bororo (Boe Ewadaru) para o português do Brasil.",
             "Use as análises do corpus CorBo, o dicionário e os exemplos paralelos abaixo.",
             "Traduza com fidelidade ao sentido; não invente conteúdo ausente da frase.",
             "", "## Notas gramaticais", res.notes.strip(), "",
             "## Palavras da frase"]
    used = {m["bororo"] for _, m in sims}
    covered = set()
    for _, m in sims:
        covered |= set(res.lemmas(m["bororo"]).split())
    word_ex = []
    for w in dict.fromkeys(words(text)):
        info = res.lookup(w)
        parts = []
        for l, u, m, ft, n in info["analyses"]:
            parts.append(f"lema={l} {u}" + (f" Morph={m}" if m else "") + (f" [{ft}]" if ft else "") + f" ({n}x)")
        for d in info["defs"]:
            parts.append(f"dic {d['entry']} ({d['pos']}): {d['def']}")
        if info.get("learned"):
            parts.append("no corpus: " + ", ".join(x[0] for x in info["learned"]))
        for d in info.get("partial", []):
            parts.append(f"talvez contém {d['entry']}: {d['def']}")
        lines.append(f"- {w}: " + ("; ".join(parts) if parts else "desconhecida"))
        content_word = not (info["analyses"] and info["analyses"][0][1] in FUNCTION_UPOS)
        lem = res.lemmas(w)
        if len(word_ex) < 6 and content_word and lem not in covered:
            found = res.with_word(w, k=1, exclude=used) or res.with_word(w, k=1, exclude=used, by_lemma=True)
            for m in found:
                used.add(m["bororo"])
                word_ex.append(m)
                covered |= set(res.lemmas(m["bororo"]).split())
    lines += ["", "## Exemplos parecidos (Bororo → Português)"]
    for _, m in sims + [(0, m) for m in word_ex]:
        lines.append(f"- {m['bororo']}\n  → {m['portuguese']}")
    lines += ["", "## Frase", text, "",
              "Responda só com a tradução em português, numa linha."]
    return "\n".join(lines)


def call_anthropic(prompt, model):
    import anthropic
    client = anthropic.Anthropic()
    msg = client.messages.create(model=model, max_tokens=400,
                                 messages=[{"role": "user", "content": prompt}])
    return msg.content[0].text.strip().splitlines()[0].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=["dev", "test"])
    ap.add_argument("--text")
    ap.add_argument("--system", choices=["tm", "gloss", "prompt"], default="prompt")
    ap.add_argument("--llm", choices=["manual", "anthropic"], default="manual")
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--memory", default="memory_filtrada",
                    choices=["memory", "memory_filtrada", "memory_restrita"])
    ap.add_argument("--tag", default="", help="sufixo no nome do arquivo de saída")
    args = ap.parse_args()
    res = Resources(args.memory)

    if args.text:
        if args.system == "prompt":
            p = build_prompt(res, args.text)
            print(call_anthropic(p, args.model) if args.llm == "anthropic" else p)
        else:
            print({"tm": sys_tm, "gloss": sys_gloss}[args.system](res, args.text))
        return

    rows = read_jsonl(DATA / f"heldout_{args.split}.jsonl")[: args.limit]
    preds = []
    for i, r in enumerate(rows):
        if args.system == "tm":
            hyp = sys_tm(res, r["bororo"])
        elif args.system == "gloss":
            hyp = sys_gloss(res, r["bororo"])
        else:
            p = build_prompt(res, r["bororo"])
            (OUT / "prompts" / args.split).mkdir(parents=True, exist_ok=True)
            (OUT / "prompts" / args.split / f"{i:03d}_{r['sent_id']}.txt").write_text(p, encoding="utf-8")
            if args.llm == "manual":
                continue
            hyp = call_anthropic(p, args.model)
            print(f"{i}\t{hyp}", file=sys.stderr)
        preds.append({"sent_id": r["sent_id"], "hyp": hyp})
    if preds:
        name = (args.system if args.system != "prompt" else f"llm-{args.model}") + args.tag
        write_jsonl(OUT / f"pred_{args.split}_{name}.jsonl", preds)
        print(f"{len(preds)} traduções em out/pred_{args.split}_{name}.jsonl")
    else:
        print(f"prompts gravados em out/prompts/{args.split}/")


if __name__ == "__main__":
    main()
