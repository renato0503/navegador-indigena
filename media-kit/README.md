# Media Kit — Navegador Indígena

Identidade visual oficial do **Navegador Indígena**, baseada no conceito **Aldeia Circular (*Pátio de Encontro*)**.

## Significado da marca

Na cultura Bororo (e em outros povos Macro-Jê), o próprio nome *Bororo* remete ao **pátio central da aldeia circular** — espaço de encontro, diálogo, memória e vida coletiva.

- **12 setores radiais:** representam a roda comunitária e a continuidade do tempo.
- **12 caminhos em caulim:** simbolizam os caminhos abertos que conectam a aldeia ao mundo.
- **Anel central e estrela luminosa:** representam o pátio de encontro e a orientação própria ao navegar na web em língua indígena.
- **Governança cultural:** criação geométrica original, sem reproduzir marcas exclusivas de clãs nem objetos cerimoniais funerários.

## Paleta oficial

| Cor | Nome | HEX | Uso |
|---|---|---|---|
| Verde-mata | Fundo principal | `#143b33` | Squircle, cabeçalhos, fundo escuro |
| Ocre dourado | Destaque principal | `#eab659` | Setores, estrela central, acentos |
| Caulim creme | Contraste claro | `#faf8f1` | Raios, anel central, fundo claro |
| Urucum | Destaque secundário | `#c94c2e` | Versão multicor, detalhes e alertas |
| Verde-folha | Pigmento multicor | `#2d8a78` | Versão multicor |
| Âmbar | Pigmento multicor | `#d58338` | Versão multicor |
| Azul-rio | Pigmento multicor | `#2b7a8c` | Versão multicor |

## Arquivos incluídos

### `icons/` — Ícones de aplicativo e favicons
- `app-icon.svg`, `app-icon-1024.png`, `app-icon-512.png`, `app-icon-256.png`, `app-icon-128.png`
- `app-icon.ico` (multi-resolução Windows: 16 a 256 px)
- `favicon.ico`, `favicon-16.png`, `favicon-32.png`, `favicon-64.png`
- `apple-touch-icon-180.png`, `android-chrome-192.png`, `android-chrome-512.png`

### `symbol/` — Símbolo isolado (fundo transparente) e cores chapadas
- `symbol-color.svg` / `symbol-color-1024.png`
- Monocromáticos (cores chapadas): `symbol-flat-green`, `symbol-flat-black`, `symbol-flat-white`, `symbol-flat-gold`, `symbol-flat-urucum` (em `.svg` e `-1024.png`)

### `multicolor/` — Versão multicor (pigmentos naturais)
- `app-icon-multicolor.svg` / `app-icon-multicolor-1024.png`
- `symbol-multicolor.svg` / `symbol-multicolor-1024.png`

### `3d/` — Versões 3D com relevo, sombra e luz
- `app-icon-3d-1024.png`
- `app-icon-3d-multicolor-1024.png`
- `symbol-3d-gold-1024.png`

### `logos/` — Logotipos com tipografia
- Horizontais (1600×420): `logo-horizontal-light`, `logo-horizontal-dark`, `logo-horizontal-multicolor` (`.svg` e `.png`) e `logo-horizontal-3d-dark.png`
- Verticais (900×960): `logo-vertical-light`, `logo-vertical-dark` (`.svg` e `.png`)

### `banners/` — GitHub e redes sociais
- `github-social-preview.png` (1280×640 — proporção oficial do Social Preview no GitHub)
- `readme-banner-dark.png` e `readme-banner-light.png` (1600×480 — topo de README)

## Como regenerar

```powershell
python scripts/build-media-kit.py
```

O script também sincroniza automaticamente `build/icon.svg`, `build/icon.png`, `build/icon.ico` e os favicons de `docs/`.
