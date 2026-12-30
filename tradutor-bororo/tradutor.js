/**
 * Tradução assistida Bororo -> Português (apoio lexical a partir do corpus CorBo).
 *
 * Porte JavaScript, para uso offline no navegador, do motor privado
 * `LanguageStructure/tradutor_bororo` (commit 04d8e8b), de Fabrício Ferraz Gerardi.
 * A mesma lógica é usada nos sistemas `tm` (memória de tradução), `gloss` e nos
 * exemplos parecidos do sistema `prompt`. O sistema `prompt` com modelo de linguagem
 * não é usado aqui: o app não envia texto para serviços externos.
 *
 * SPDX-License-Identifier: AGPL-3.0-or-later
 * Copyright (C) 2026 Fabrício Ferraz Gerardi (motor original)
 * Uso interno/privado: não distribuir sem tratar a licença AGPL-3.0-or-later.
 */
const TradutorApi = (() => {
  const FUNCTION_UPOS = new Set(['ADP', 'PRON', 'DET', 'CCONJ', 'SCONJ', 'AUX', 'PART', 'PUNCT'])
  const W_CHAR = 0.8
  const LAMBDA = 0.6

  const fold = value => String(value ?? '').normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
  /** Normaliza para comparar textos: minúsculas, sem acentos, sem pontuação. */
  const norm = text => fold(text).replace(/[^\p{L}\p{N}_\s]/gu, ' ').replace(/\s+/g, ' ').trim()
  const words = text => String(text ?? '').match(/[\p{L}\p{N}_]+/gu) || []
  const splitTerms = text => text ? text.split(' ') : []

  /** N-gramas de caracteres no formato `char_wb` do scikit-learn (2 a 5). */
  function charNgrams(text, min = 2, max = 5) {
    const out = []
    for (const w of norm(text).split(' ')) {
      if (!w) continue
      const padded = ' ' + w + ' '
      const len = padded.length
      for (let n = min; n <= max; n++) {
        let offset = 0
        out.push(padded.slice(0, n))
        while (offset + n < len) {
          offset += 1
          out.push(padded.slice(offset, offset + n))
        }
        if (offset === 0) break
      }
    }
    return out
  }

  /**
   * Índice TF-IDF (sublinear_tf, smooth_idf, L2) com listas invertidas por id de termo.
   * `docTerms(i)` devolve os termos (com repetição) do documento i; é chamado duas vezes
   * para não manter todos os n-gramas em memória ao mesmo tempo.
   */
  function buildIndex(n, docTerms) {
    const vocab = new Map()
    const df = []
    let stamp = new Int32Array(64)
    for (let i = 0; i < n; i++) {
      for (const t of docTerms(i)) {
        let id = vocab.get(t)
        if (id === undefined) {
          id = df.length
          vocab.set(t, id)
          df.push(0)
          if (id >= stamp.length) {
            const bigger = new Int32Array(Math.max(stamp.length * 2, id + 16))
            bigger.set(stamp)
            stamp = bigger
          }
        }
        if (stamp[id] !== i + 1) { stamp[id] = i + 1; df[id]++ }
      }
    }
    const idf = new Float64Array(df.length)
    for (let id = 0; id < df.length; id++) idf[id] = Math.log((1 + n) / (1 + df[id])) + 1
    const postIds = new Array(idf.length)
    const postW = new Array(idf.length)
    const counts = new Int32Array(idf.length)
    const touched = []
    for (let i = 0; i < n; i++) {
      touched.length = 0
      for (const t of docTerms(i)) {
        const id = vocab.get(t)
        if (counts[id]++ === 0) touched.push(id)
      }
      let sq = 0
      const tmp = new Float64Array(touched.length * 2)
      for (let j = 0; j < touched.length; j++) {
        const id = touched[j]
        const w = (1 + Math.log(counts[id])) * idf[id]
        tmp[j * 2] = id
        tmp[j * 2 + 1] = w
        sq += w * w
        counts[id] = 0
      }
      const inv = sq > 0 ? 1 / Math.sqrt(sq) : 0
      for (let j = 0; j < touched.length; j++) {
        const id = tmp[j * 2]
        let ids = postIds[id]
        if (!ids) { postIds[id] = ids = []; postW[id] = [] }
        ids.push(i)
        postW[id].push(tmp[j * 2 + 1] * inv)
      }
    }
    return {vocab, idf, postIds, postW, n}
  }

  function queryIndex(index, terms) {
    const scores = new Float64Array(index.n)
    const counts = new Map()
    for (const t of terms) {
      const id = index.vocab.get(t)
      if (id !== undefined) counts.set(id, (counts.get(id) || 0) + 1)
    }
    let sq = 0
    const tmp = []
    for (const [id, k] of counts) {
      const w = (1 + Math.log(k)) * index.idf[id]
      tmp.push(id, w)
      sq += w * w
    }
    if (!sq) return scores
    const inv = 1 / Math.sqrt(sq)
    for (let j = 0; j < tmp.length; j += 2) {
      const id = tmp[j]
      const ids = index.postIds[id]
      const ws = index.postW[id]
      const qw = tmp[j + 1] * inv
      for (let p = 0; p < ids.length; p++) scores[ids[p]] += qw * ws[p]
    }
    return scores
  }

  /**
   * @param {any} data pacote gerado por connectors/tradutor.py
   */
  class Engine {
    constructor(data) {
      if (!data || !Array.isArray(data.rows)) throw new Error('Pacote do tradutor inválido.')
      this.meta = data
      this.memory = data.rows.map(r => ({
        bororo: r[0], portuguese: r[1], source: r[2], unit: r[3], domain: r[4] || null
      }))
      this.analyses = data.analyses || {}
      this.dictionary = data.dictionary || {}
      this.links = data.links || {}
      this.glosses = data.glosses || {}
      this.lemmaTexts = this.memory.map(m => this.lemmas(m.bororo))
      this.lemmaSets = this.lemmaTexts.map(text => new Set(splitTerms(text)))
      this.charIndex = buildIndex(this.memory.length, i => charNgrams(this.memory[i].bororo))
      this.lemmaIndex = buildIndex(this.memory.length, i => splitTerms(this.lemmaTexts[i]))
    }

    /** Sequência de lemas (forma desconhecida = ela mesma), separada por espaço. */
    lemmas(text) {
      const out = []
      for (const w of words(text)) {
        const a = this.analyses[w.toLowerCase()]
        out.push((a && a.length ? a[0][0] : w).toLowerCase())
      }
      return out.join(' ')
    }

    /** Escolhas do dicionário para uma chave, com as mesmas variações do motor. */
    entries(key) {
      key = String(key).toLowerCase()
      const cands = [key, key.replace(/\s*\(.*?\)/g, ''), key.replace(/\s*\d+$/, '')]
      const seen = new Set()
      const out = []
      for (const c of cands) {
        for (const e of this.dictionary[c.trim()] || []) {
          const t = e.pos + '\u0000' + e.def
          if (!seen.has(t)) { seen.add(t); out.push(e) }
        }
      }
      return out
    }

    /** Análises do corpus, sentidos do dicionário e glosas aprendidas de uma forma. */
    lookup(form) {
      const f = String(form ?? '').toLowerCase()
      const analyses = (this.analyses[f] || []).slice(0, 2)
      const info = {form, analyses, defs: []}
      const keys = [f, ...(this.links[f] || []), ...analyses.map(a => a[0])]
      const seen = new Set()
      for (const k of keys) {
        for (const e of this.entries(k)) {
          const t = k + '\u0000' + e.def
          if (seen.has(t)) continue
          seen.add(t)
          info.defs.push({entry: k, pos: e.pos, def: e.def})
        }
      }
      const learned = this.glosses['F:' + f] || []
      if (analyses.length) {
        const lemmaGloss = this.glosses['L:' + String(analyses[0][0]).toLowerCase()] || []
        const known = new Set(learned.map(x => x[0]))
        for (const x of lemmaGloss) if (!known.has(x[0])) learned.push(x)
      }
      const used = new Set(learned.map(x => String(x[0]).slice(0, 6)))
      const overlap = def => {
        const ws = norm(def).split(' ').filter(Boolean)
        let hits = 0
        for (const w of ws) if (used.has(w.slice(0, 6))) hits++
        return hits
      }
      info.defs = info.defs
        .map((d, i) => ({d, i, n: overlap(d.def)}))
        .sort((a, b) => b.n - a.n || a.i - b.i)
        .slice(0, 4)
        .map(x => x.d)
      const functional = analyses.length > 0 && FUNCTION_UPOS.has(analyses[0][1])
      info.learned = functional ? [] : learned.filter(x => x[1] >= 0.08 && x[2] >= 2).slice(0, 5)
      if (!analyses.length && !info.defs.length) {
        const nf = norm(f)
        const subs = Object.keys(this.dictionary)
          .filter(k => k.length >= 3 && /^\p{L}+$/u.test(k) && nf.includes(k))
          .sort((a, b) => b.length - a.length || (a < b ? -1 : a > b ? 1 : 0))
          .slice(0, 3)
        info.partial = subs.map(k => ({entry: k, def: this.dictionary[k][0].def}))
      }
      return info
    }

    /**
     * Exemplos parecidos do corpus (caracteres + lemas, escolhendo os que cobrem
     * palavras ainda não cobertas). `domain` restringe a um domínio editorial.
     */
    similar(text, k = 8, {mode = 'cover', domain = 'all', penalizeBiblical = true} = {}) {
      if (!this.memory.length) return []
      const charScores = queryIndex(this.charIndex, charNgrams(text))
      const lemmaTerms = splitTerms(this.lemmas(text))
      const lemmaScores = queryIndex(this.lemmaIndex, lemmaTerms)
      const sims = new Float64Array(this.memory.length)
      for (let i = 0; i < sims.length; i++) {
        let s = W_CHAR * charScores[i] + (1 - W_CHAR) * lemmaScores[i]
        if (penalizeBiblical && this.memory[i].domain === 'biblical') s *= 0.7
        sims[i] = s
      }
      const ranked = Array.from(sims.keys()).sort((a, b) => sims[b] - sims[a] || a - b)
      const top = []
      for (const i of ranked) {
        if (domain !== 'all' && this.memory[i].domain !== domain) continue
        top.push(i)
        if (top.length >= k * 8) break
      }
      const order = top.filter(i => !(this.memory[i].unit !== 'frase' && words(this.memory[i].bororo).length > 40))
      if (mode !== 'cover') {
        return order.slice(0, k).map(i => ({score: sims[i], row: this.memory[i]}))
      }
      const need = new Set(lemmaTerms)
      const covered = new Set()
      const pool = order.slice(0, k * 5)
      const out = []
      while (pool.length && out.length < k) {
        let bestPos = 0
        let bestGain = -Infinity
        for (let p = 0; p < pool.length; p++) {
          const i = pool[p]
          let fresh = 0
          for (const l of this.lemmaSets[i]) if (need.has(l) && !covered.has(l)) fresh++
          const gain = sims[i] + LAMBDA * fresh / Math.max(1, need.size)
          if (gain > bestGain) { bestGain = gain; bestPos = p }
        }
        const i = pool.splice(bestPos, 1)[0]
        for (const l of this.lemmaSets[i]) if (need.has(l)) covered.add(l)
        out.push({score: sims[i], row: this.memory[i]})
      }
      return out
    }

    /** Sugestão por memória de tradução: o português do exemplo mais próximo. */
    tm(text, domain = 'all') {
      const [hit] = this.similar(text, 1, {domain})
      return hit ? hit.row.portuguese : ''
    }

    /** Glosa palavra a palavra (primeiro sentido do dicionário, ou a própria forma). */
    gloss(text) {
      return words(text).map(w => {
        const info = this.lookup(w)
        return info.defs.length ? info.defs[0].def.split(/[,;]/)[0].trim() : w
      }).join(' ')
    }
  }

  return {Engine, create: data => new Engine(data), fold, norm, words, charNgrams}
})()

if (typeof module !== 'undefined') module.exports = TradutorApi
else /** @type {any} */ (window).Tradutor = TradutorApi
