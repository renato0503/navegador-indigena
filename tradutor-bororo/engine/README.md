# Tradutor Bororo → Português (protótipo, versão 2)

Protótipo de tradução assistida por corpus para o Bororo (Boe Ewadaru), construído sobre o CorBo.
Não altera o corpus: lê uma cópia fixa do `Bororo-Corpus` e grava tudo em `data/` e `out/`.

- **Versão do corpus:** `96bd2b4` (main de 29/12/2026), registrada em `data/version.json`. A v1 (18/12) usava `b0902b3`.
- **Licença dos dados:** derivados do CorBo (CC BY 4.0). O *Pao Kurirewu Bataru Kurirewu* (CC BY-NC-ND) não entra.
- **Licença do código:** GNU AGPL-3.0 ou posterior (ver `LICENSE` e a seção Licença, no fim).
- **No repositório:** código, frases de avaliação (`data/heldout_*`, `data/version.json`) e resultados. Memória, léxico, glosas e listas de desalinhamento são derivados: `run_all.sh` os refaz em `data/` (ignorados pelo git).

## Como rodar

```bash
pip install -r requirements.txt
sh run_all.sh ~/Bororo-Corpus data          # refaz tudo; "data" mantém as mesmas frases de teste
python translate.py --split dev --system tm  # baseline: memória de tradução
python translate.py --split dev --system prompt --llm manual            # só grava os prompts
ANTHROPIC_API_KEY=... python translate.py --split test --system prompt --llm anthropic
python translate.py --text "Icare ure maku cenai ."                     # mostra o contexto de uma frase
python evaluate.py --split test out/pred_test_tm.jsonl
python diagnose.py --split test             # o que o contexto oferece, sem chamar modelo
```

`run_all.sh` roda, em ordem: `build_data.py`, `learn_lexicon.py` (memória completa), `align_check.py`,
`clean_memory.py` e `learn_lexicon.py` (memória limpa). Fixa `PYTHONHASHSEED=0`, então duas rodadas dão dados idênticos.

## Como funciona

Para cada frase em Bororo, `translate.py` monta um contexto e o entrega a um modelo de linguagem:

1. **Análises do corpus** para cada palavra: lema, UPOS, `Morph` e traços, com frequência (CoNLL-U, sem as frases de teste).
2. **Dicionário público** do site, com os sentidos ordenados pelo uso no corpus.
3. **Glosas aprendidas** (novo na v2): palavras portuguesas que mais acompanham cada lema nas traduções (coeficiente de Dice), só para palavras de conteúdo.
4. **Exemplos paralelos:** busca por caracteres e por lemas, escolhendo exemplos que juntos cubram mais palavras da frase (v2). Mais um exemplo curto para cada palavra de conteúdo ainda não coberta.
5. **Notas gramaticais** (`grammar_notes.md`), mais os morfemas gramaticais do dicionário.

## Conjuntos de avaliação

- `data/heldout_test.jsonl` (200 frases) e `data/heldout_dev.jsonl` (100): **as mesmas frases da v1**, com texto e tradução do corpus atual.
- `data/heldout_mudancas.tsv`: frases de avaliação que mudaram no corpus desde a rodada anterior (na v2: 5 frases, com reticências, *Boererogu* e uma concordância). Cada rodada reescreve o arquivo; o histórico fica no git, então faça commit dele junto com as frases.
- Essas frases e qualquer trecho que as contenha ficam fora da memória, do léxico e das glosas aprendidas.
- **Ainda falta a conferência do FFG:** `data/heldout_conferir.tsv`. Algumas referências do gold continuam trocadas (ex.: 872-6, 458-4, 939-9).

## Resultados

Teste completo (200 frases), sem modelo de linguagem:

| | v1 (18/12) | v2 (29/12) |
|---|---|---|
| Memória de tradução, chrF++ | 22,3 | 25,5 |
| Melhor dos 8 exemplos, chrF por frase | 40,5 | 41,7 |
| Palavras da referência cobertas pelas glosas da frase | 32,8% | 56,9% |
| Palavras da referência cobertas pelo contexto inteiro | 72,8% | 76,2% |

Ablação no teste (cobertura do contexto / memória de tradução):

| Passo | Cobertura | chrF++ |
|---|---|---|
| Corpus de 29/12, método da v1 | 73,2% | 23,1 |
| + limpeza nova da memória | 74,4% | 23,8 |
| + glosas aprendidas | 76,2% | 23,8 |
| + busca por lemas e cobertura | 76,2% | 25,5 |

Modelo de linguagem com o contexto (Claude, à mão, sem ver as referências):

| Amostra | Glosa | Memória | Modelo + contexto |
|---|---|---|---|
| v1: frases 0–39 do teste (39) | 12,6 | 23,6 | 44,7 |
| v2: frases 40–79 do teste (36) | 15,0 | 26,0 | 52,1 |

As duas amostras são de frases diferentes, então não medem a diferença entre v1 e v2. Na v2 ficaram de fora 044, 052, 053 e 062, porque as traduções delas já tinham aparecido em listas de revisão nesta conversa.

## Desalinhamento das traduções

`align_check.py` compara cada tradução com as das linhas vizinhas, usando o dicionário e as glosas aprendidas. O ruído (frases vizinhas falam do mesmo assunto) aparece igual para os dois lados. O deslocamento real do corpus vai para trás: a tradução certa está numa linha anterior. Por isso só se marca o deslocamento para trás com margem clara, ou qualquer um com margem grande.

- **Calibração:** marca 0,2% das frases `dic`, 0,8% de Nonato, 1,3% de AdugoBiri e 13,3% das frases de `sent_id` numérico.
- **`data/desalinhamento_provavel.tsv`:** 1.155 frases, com a tradução vizinha sugerida.
- **`data/desalinhamento_documentos.tsv`:** 113 de 982 documentos numéricos marcados como deslocados (ex.: 490, em que a tradução de cada frase está na linha anterior).
- **Na memória:** saem as frases marcadas e as frases não gold dos documentos deslocados. O corpus não muda: a correção das traduções é decisão do FFG.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `run_all.sh` | refaz todos os dados |
| `build_data.py` | teste, dev, memória e léxico (`--keep-heldout` mantém as frases de avaliação) |
| `learn_lexicon.py` | glosas aprendidas do corpus paralelo |
| `align_check.py` | detecção de traduções desalinhadas, por frase e por documento |
| `clean_memory.py` | memórias filtrada e restrita |
| `translate.py` | sistemas `tm`, `gloss` e `prompt` |
| `diagnose.py` | medidas do contexto sem modelo (oráculo@k, cobertura) |
| `evaluate.py` | chrF++/BLEU e planilha lado a lado |
| `grammar_notes.md` | notas gramaticais do prompt (rascunho para revisão) |
| `resultados/` | saídas e planilhas de avaliação de cada versão (v1 de 18/12, v2 de 29/12) |

## Licença

- **Código** (`*.py`, `run_all.sh`): GNU Affero General Public License, versão 3 ou posterior (`AGPL-3.0-or-later`), texto em `LICENSE`. Quem distribuir uma versão modificada, ou oferecê-la como serviço pela rede, precisa disponibilizar o código-fonte dessa versão sob a mesma licença.
- **Dados** (`data/`, `resultados/`, `grammar_notes.md`): derivados do CorBo e distribuídos sob a mesma licença dele, Creative Commons Atribuição 4.0 (CC BY 4.0). Cite o CorBo (Ferraz Gerardi, *CorBo — Corpus da Língua Bororo*, Zenodo, DOI 10.5281/zenodo.12110451). O *Pao Kurirewu Bataru Kurirewu* (CC BY-NC-ND 4.0) não é usado.

Copyright (C) 2026 Fabrício Ferraz Gerardi.

