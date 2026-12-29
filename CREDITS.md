# Créditos e Licenças — Navegador Indígena

O **Navegador Indígena** é um projeto sem fins comerciais, de código aberto, voltado à educação, pesquisa e vitalidade de línguas indígenas brasileiras.

## Software

- **Coordenação:** Renato Rosa
- **Licença do código-fonte:** MIT (ver `LICENSE`)
- **Motor:** Electron / Chromium

## Dados linguísticos embutidos

### Bororo (`bor`)
- **Fonte:** *CorBo: Corpus da Língua Bororo*, versão `0.11.0`, organizado por **Fabrício Ferraz Gerardi** (`LanguageStructure`).
- **DOI:** `10.5281/zenodo.12110451`
- **Licença:** CC BY 4.0 (ver `language-packs/bor/LICENSE.txt` e `language-packs/bor/CITATION.cff`)
- **Escopo:** índice lexical público, módulos pedagógicos públicos, corpus paralelo (com exclusão explícita da obra restrita *Pão Kurirewu Bataru*, CC BY-NC-ND 4.0) e inventário de tokenização.

### Acervos comunitários opcionais (não embutidos nesta distribuição)
- O acervo *Boe Eno Moto* (`plataformasindigenas/boeenomoto`) e futuros pacotes comunitários são instalados apenas mediante autorização documentada (CLPI/FPIC), seguindo `contexto/governanca.md`.

## Modelos de voz (serviço opcional, não embutido)

O aplicativo não embute modelos de inteligência artificial. Quando o usuário ativa o serviço local ou remoto `services/voice-api`, são baixados sob demanda:
- `facebook/mms-tts-bor`, `facebook/mms-1b-all`, `facebook/mms-tts-ter` (Meta, CC BY-NC 4.0)
- `gustapoll/tts-bororo` e `gustapoll/asr-bororo` (Gustavo Polleti, CC BY-NC 4.0)

Esses modelos destinam-se exclusivamente a uso não comercial, e a interface sempre identifica a origem do áudio (*Gravação humana* ou *Voz sintética (experimental)*).
