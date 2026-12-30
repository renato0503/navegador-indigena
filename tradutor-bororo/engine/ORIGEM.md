# Tradutor Bororo → Português (origem)

Cópia fixada do repositório privado
[`LanguageStructure/tradutor_bororo`](https://github.com/LanguageStructure/tradutor_bororo),
no commit `04d8e8b10ad14d0ad2e015f77d75c659d450954f` (29/12/2026), por Fabrício
Ferraz Gerardi (LanguageStructure).

- **Licença do código** (`*.py`, `run_all.sh`): GNU AGPL-3.0-or-later — ver `LICENSE`.
- **Licença dos dados** (`data/`, `resultados/`, `grammar_notes.md`): CC BY 4.0,
  derivados do CorBo.
- **Distribuição:** por parceria com o autor (decisão do coordenador em 29/12/2026), o
  pacote gerado (`language-packs/bor/translator.json`), o porte `src/tradutor.js` e o texto
  da licença AGPL entram nos instaladores e nos `.nipack`, com atribuição em `CREDITS.md`.
  O código-fonte do motor continua no repositório privado `renato0503/NavegadorIndigena`.

## Como os dados do navegador são gerados

O pacote compacto usado pelo app (`language-packs/bor/translator.json`) é gerado por:

```powershell
python connectors/tradutor.py --repo C:\caminho\Bororo-Corpus
```

O script confere a revisão `96bd2b47fd1e4abb10004e7581880afa86a87be9` do
`LanguageStructure/Bororo-Corpus`, o SHA-256 combinado dos arquivos de entrada e roda
as etapas do motor (`build_data.py`, `learn_lexicon.py`, `align_check.py`,
`clean_memory.py`) dentro desta pasta. Os arquivos derivados ficam em `data/` (ignorados
pelo git) e o pacote final vai para `language-packs/bor/translator.json`.

O sistema `prompt` (que chamaria uma API de modelo de linguagem) não é usado no
navegador: o app funciona offline e não envia texto para serviços externos.
