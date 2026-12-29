<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media-kit/banners/readme-banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="media-kit/banners/readme-banner-light.png">
    <img alt="Navegador Indígena — Navegador desktop offline-first para línguas indígenas brasileiras" src="media-kit/banners/readme-banner-dark.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://renato0503.github.io/navegador-indigena/"><strong>Página de Download</strong></a> ·
  <a href="https://github.com/renato0503/navegador-indigena/releases"><strong>Releases</strong></a> ·
  <a href="media-kit/README.md"><strong>Media Kit</strong></a>
</p>

<p align="center">
  <strong>Português</strong> ·
  <a href="README.en.md">English</a> ·
  <a href="README.bor.md">Bororo (bor)</a> ·
  <a href="README.ter.md">Terena (ter)</a>
</p>

<p align="center">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-143b33?style=flat-square">
  <img alt="Dados CorBo CC BY 4.0" src="https://img.shields.io/badge/CorBo-CC%20BY%204.0-eab659?style=flat-square&labelColor=143b33">
  <img alt="Offline-first" src="https://img.shields.io/badge/uso-offline--first-2d8a78?style=flat-square">
  <img alt="Plataformas" src="https://img.shields.io/badge/desktop-Windows%20%C2%B7%20Linux%20%C2%B7%20macOS-143b33?style=flat-square">
  <img alt="Idiomas" src="https://img.shields.io/badge/idiomas-PT%20%2F%20EN%20%E2%86%94%20Bororo%20%26%20Terena-c94c2e?style=flat-square">
</p>

---

O **Navegador Indígena** é um navegador web desktop de código aberto, gratuito, sem fins comerciais e **offline-first**, criado para fortalecer o uso cotidiano, escolar e comunitário de línguas indígenas brasileiras no computador.

Começa pelo **Bororo (`bor`)** — com dicionário, morfologia, corpus paralelo, tradução assistida, trilhas de aprendizagem e oficina de escrita com impressão A4 — e já traz a base preparada para o **Terena (`ter`)** e futuras línguas parceiras (**Enawenê-Nawê**, **Haliti-Paresi** e **Xavante**).

---

## Baixar agora

Acesse a **[Página de Download](https://renato0503.github.io/navegador-indigena/)** ou escolha o pacote diretamente em **[GitHub Releases](https://github.com/renato0503/navegador-indigena/releases)**:

| Sistema | Pacote | Observações |
|---|---|---|
| **Windows (64 bits)** | Instalador `.exe` (NSIS) | Instala por usuário, **sem exigir senha de administrador**. Preserva favoritos, caderno e pacotes ao atualizar. |
| **Windows (64 bits)** | Portátil `.zip` | Descompacte em qualquer pasta ou leve pronto em um **pendrive**. |
| **Linux (64 bits)** | `.AppImage` e `.deb` | Compatível com Ubuntu, Debian e laboratórios escolares públicos. |
| **macOS** | `.dmg` (`arm64` e `x64`) | Apple Silicon e Intel. |
| **Escolas sem internet** | `bor.nipack` | Pacote independente de idioma importável por pendrive em *Configurações → Pacotes de idioma*. |

<details>
<summary><strong>Conferência de integridade (SHA-256) e primeiro aviso do Windows / macOS</strong></summary>

1. Baixe `SHA256SUMS.txt` junto com o instalador na página de Releases.
2. No **Windows (PowerShell)**:
   ```powershell
   Get-FileHash .\NavegadorIndigena-0.1.0-win-x64.exe -Algorithm SHA256
   ```
3. No **Linux / macOS**:
   ```bash
   sha256sum -c SHA256SUMS.txt
   ```
4. **SmartScreen / Gatekeeper:** enquanto o projeto não possui certificado comercial de assinatura digital, o Windows pode exibir *"O Windows protegeu o computador"* — clique em **Mais informações → Executar assim mesmo**. No macOS, clique com o botão direito no aplicativo e escolha **Abrir**.

</details>

---

## O que funciona 100% sem internet

| Recurso | Como ajuda na escola e na comunidade |
|---|---|
| **Dicionário Bororo (CorBo)** | Consulta instantânea em memória com busca por forma exata, lema/morfologia, autocompletar e **idioma-ponte Português ou Inglês** (`PT / EN ↔ Bororo`). |
| **Exemplos reais em contexto** | Até 5 frases paralelas reais por verbete com prioridade para textos **escolares e documentais**. |
| **Tradução assistida** | Recupera frases semelhantes do corpus paralelo e mostra a glosa palavra a palavra (apoio lexical transparente — não inventa traduções automáticas). |
| **Trilhas e oficina escolar** | Degraus e lições do CorBo, atividades por faixa etária, caderno de escrita salvo no dispositivo e exportação **PDF / impressão A4** em folha em branco ou preenchida. |
| **Modo imersivo e acessibilidade** | Perfil bilíngue, monolíngue/imersivo e infantil/escolar; temas claro, escuro e alto contraste (WCAG 2.1 AA/AAA) e ampliação de fonte até **150%**. |
| **Teclado virtual + Keyman** | Barra de caracteres para páginas locais e externas + pacote aberto (MIT) para [Keyman](keyboards/bororo/README.md) (Windows, macOS, Linux, Android, iOS e web). |
| **Corretor ortográfico local** | Dicionário Hunspell Bororo servido localmente em `127.0.0.1` (sem acesso à rede), sinalizando formas ainda não revisadas. |
| **Atualização por pendrive (`.nipack`)** | Importe e exporte pacotes `.nipack` com validação SHA-256 e recarga imediata — pensado para escolas sem internet. |
| **Voz opcional (TTS / ASR)** | Serviço local/remoto separado; **gravações humanas sempre têm prioridade**, voz sintética é rotulada como experimental e comandos falados sempre pedem confirmação. |

---

## Identidade Visual & Media Kit

A marca **Aldeia Circular (*Pátio de Encontro*)** inspira-se no pátio central da aldeia circular — espaço de encontro, diálogo e memória — sem reproduzir marcas exclusivas de clãs nem objetos cerimoniais funerários.

<p align="center">
  <img src="media-kit/icons/app-icon-512.png" alt="Ícone oficial" width="130">
  &nbsp;&nbsp;
  <img src="media-kit/3d/app-icon-3d-1024.png" alt="Ícone 3D" width="130">
  &nbsp;&nbsp;
  <img src="media-kit/multicolor/app-icon-multicolor-1024.png" alt="Ícone multicor" width="130">
  &nbsp;&nbsp;
  <img src="media-kit/3d/app-icon-3d-multicolor-1024.png" alt="Ícone 3D multicor" width="130">
  &nbsp;&nbsp;
  <img src="media-kit/symbol/symbol-flat-green-1024.png" alt="Símbolo chapado" width="130">
</p>

Todos os **47 arquivos** (SVG, PNG até 1024×1024, `.ico`, favicons, cores chapadas, multicor, 3D, logotipos horizontais/verticais e banners) estão em **[media-kit/README.md](media-kit/README.md)**.

---

## Recursos abertos para o ecossistema

- **Teclado Bororo no Keyman (MIT):** [`keyboards/bororo/`](keyboards/bororo/README.md) — cobre todos os 22 grafemas do Bororo em desktop, celular e web.
- **Dados básicos Unicode CLDR (`bor`):** [`cldr/bor.xml`](cldr/README.md) — preparação do pacote LDML para habilitar o idioma em sistemas operacionais e navegadores.

---

## Governança Comunitária (CLPI / FPIC & CARE)

- **Soberania de dados:** acervos comunitários externos só entram mediante consentimento livre, prévio e informado (**CLPI/FPIC**) documentado, com procedimento rápido de retirada de conteúdo.
- **Respeito a licenças:** a obra *Pão Kurirewu Bataru* (`CC BY-NC-ND 4.0`) é estritamente isolada e nunca entra em índices derivados.
- **Zero invenção linguística:** traduções da interface em Bororo e Terena só são publicadas após revisão de falantes nativos.

---

## Créditos e Licenças

- **Coordenação:** Renato Rosa
- **Dados Bororo embutidos:** *CorBo: Corpus da Língua Bororo* (`v0.11.0`, DOI [`10.5281/zenodo.12110451`](https://doi.org/10.5281/zenodo.12110451)), organizado por **Fabrício Ferraz Gerardi** (`LanguageStructure`), sob licença **CC BY 4.0**.
- **Código e artes do Media Kit:** licença **MIT** ([LICENSE](LICENSE) · [CREDITS.md](CREDITS.md)).

Quer contribuir com revisão linguística, testes em escola ou novas línguas? Veja [CONTRIBUTING.md](CONTRIBUTING.md).
