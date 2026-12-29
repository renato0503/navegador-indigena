# Teclado Bororo para Keyman (`bor`)

Teclado aberto sob licença **MIT** para a língua **Bororo** (`ISO 639-3: bor`), compatível com **Windows, macOS, Linux, Android, iOS e web** via [Keyman](https://keyman.com/).

Cobre integralmente a ortografia declarada em `language-packs/bor/manifest.json`:
`a b c d e g i j k m n o p r t u w á é í ó ú` (maiúsculas e minúsculas).

> **Origem e licença:** criação original sob licença MIT. Não utiliza nem redistribui os teclados da SIL Brasil (que são restritos a uso pessoal).

## Como compilar localmente

Com Node.js instalado e o compilador oficial do Keyman (`@keymanapp/kmc`):

```powershell
npx @keymanapp/kmc build keyboards/bororo
```

Isso gera:
- `build/bororo.kmx` (Windows, macOS e Linux)
- `build/bororo.js` (KeymanWeb, Android e iOS)
- `build/bororo.kmp` (pacote instalável multiplataforma)

## Publicação no catálogo oficial do Keyman

Para disponibilizar o teclado diretamente no aplicativo Keyman (inclusive no Android sem instalação manual):
1. Revisar o layout com falantes Bororo.
2. Abrir um Pull Request em `keymanapp/keyboards` dentro de `release/b/bororo/` com os arquivos desta pasta.
