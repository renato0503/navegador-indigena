# Dados básicos para o Unicode CLDR — Bororo (`bor`)

Este diretório prepara o arquivo LDML mínimo exigido pelo [Unicode CLDR (Core Data for New Locales)](https://cldr.unicode.org/index/cldr-spec/core-data-for-new-locales) para habilitar o código `bor` em bibliotecas ICU, sistemas operacionais e navegadores (Chromium e Firefox).

## O que contém `bor.xml`
- Identidade linguística: `bor` (ISO 639-3).
- Caracteres exemplares principais: os 22 grafemas declarados em `language-packs/bor/manifest.json` (`a á b c d e é g i í j k m n o ó p r t u ú w`).
- Caracteres auxiliares (empréstimos do português), índice alfabético, pontuação, aspas e separadores numéricos.

## Próximo passo comunitário
1. Revisar o autônimo (`Boe Wadáru` / `Bororo`) e os caracteres exemplares com falantes Bororo e com o linguista Fabrício Ferraz Gerardi.
2. Submeter `bor.xml` na janela de coleta antecipada do CLDR para línguas digitalmente desfavorecidas (DDL).
3. Repetir o mesmo fluxo para Terena (`ter`) assim que `language-packs/ter/manifest.json` tiver sua ortografia revisada.
