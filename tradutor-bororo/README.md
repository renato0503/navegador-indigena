# Tradutor Bororo → Português — código-fonte correspondente (AGPL-3.0-or-later)

Este diretório reúne o código-fonte do componente de **tradução assistida** distribuído no
Navegador Indígena a partir da versão **v0.2.0**, para atender à licença
**GNU AGPL-3.0-or-later** do motor original.

- **Motor original:** [`LanguageStructure/tradutor_bororo`](https://github.com/LanguageStructure/tradutor_bororo),
  de **Fabrício Ferraz Gerardi**, commit `04d8e8b10ad14d0ad2e015f77d75c659d450954f`.
  Cópia em [`engine/`](engine/) (arquivos de avaliação e resultados sob CC BY 4.0, do CorBo;
  código sob AGPL-3.0-or-later — ver [`LICENSE`](LICENSE)).
- **Porte JavaScript usado no aplicativo:** [`tradutor.js`](tradutor.js)
  (corresponde a `src/tradutor.js` no repositório de desenvolvimento).
- **Conector que gera o pacote de dados** `language-packs/bor/translator.json`
  (dados derivados do CorBo, CC BY 4.0): [`connectors/tradutor.py`](connectors/tradutor.py).

O sistema `prompt` do motor (que chamaria um modelo de linguagem) não é usado no
aplicativo: a tradução assistida é apoio lexical offline por recuperação no corpus
(sugestão por memória de tradução, glosas e frases semelhantes).

Créditos e licenças completos: [`../CREDITS.md`](../CREDITS.md).
