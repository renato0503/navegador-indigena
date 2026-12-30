<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme-banner-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme-banner-light.png">
    <img alt="Navegador Indígena — Navegador desktop offline-first para línguas indígenas brasileiras" src="assets/readme-banner-dark.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://renato0503.github.io/navegador-indigena/"><strong>⬇ Página de Download</strong></a> ·
  <a href="https://github.com/renato0503/navegador-indigena/releases/latest"><strong>Última Versão (v0.2.0)</strong></a> ·
  <a href="https://github.com/renato0503/navegador-indigena/issues"><strong>Enviar Feedback</strong></a>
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
  <img alt="Offline-first" src="https://img.shields.io/badge/funciona-offline-2d8a78?style=flat-square">
  <img alt="Plataformas" src="https://img.shields.io/badge/desktop-Windows%20%C2%B7%20Linux%20%C2%B7%20macOS-143b33?style=flat-square">
</p>

---

O **Navegador Indígena** é um navegador desktop gratuito, de código aberto e **feito para funcionar sem internet**, criado para fortalecer o uso cotidiano e escolar de línguas indígenas brasileiras — começando pelo **Bororo (`bor`)** e com base preparada para o **Terena (`ter`)**.

---

## Como baixar e instalar (Windows)

### Opção 1 — Instalador (recomendado, não precisa ser administrador)
1. Baixe **[NavegadorIndigena-0.2.0-win-x64.exe](https://github.com/renato0503/navegador-indigena/releases/latest/download/NavegadorIndigena-0.2.0-win-x64.exe)** (ou acesse a [Página de Download](https://renato0503.github.io/navegador-indigena/)).
2. Dê dois cliques no arquivo baixado.
   - Se o Windows mostrar a tela azul do **SmartScreen** (*"O Windows protegeu o computador"*), clique em **Mais informações → Executar assim mesmo**. *(O projeto ainda não possui certificado comercial de assinatura digital; você pode conferir o arquivo com `SHA256SUMS.txt`.)*
3. Siga o assistente (instala na sua conta de usuário, sem pedir senha de administrador) e abra o **Navegador Indígena** pelo atalho na Área de Trabalho ou Menu Iniciar.

### Opção 2 — Versão portátil (pendrive, sem instalar nada)
1. Baixe **[NavegadorIndigena-0.2.0-win-x64.zip](https://github.com/renato0503/navegador-indigena/releases/latest/download/NavegadorIndigena-0.2.0-win-x64.zip)**.
2. Extraia a pasta inteira para o computador ou pendrive.
3. Abra **`Navegador Indígena.exe`** dentro da pasta extraída.

### Outros arquivos na Release
- **`bor.nipack`** — pacote independente do idioma Bororo para testar atualização offline via pendrive em **Configurações → Pacotes de idioma → Importar pacote (.nipack)**.
- **`SHA256SUMS.txt`** — hashes SHA-256 para conferir a integridade dos arquivos baixados (`Get-FileHash .\NavegadorIndigena-0.2.0-win-x64.exe -Algorithm SHA256`).

### Linux e macOS
- **Linux (x64):** [AppImage](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-linux-x86_64.AppImage) · [.deb](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-linux-amd64.deb)
- **macOS:** [Intel (x64) .dmg](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-mac-x64.dmg) · [Apple Silicon (arm64) .dmg](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-mac-arm64.dmg) · portáteis [.zip Intel](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-mac-x64.zip) e [.zip arm64](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-mac-arm64.zip)

---

## Roteiro rápido para testar o navegador

Depois de abrir o **Navegador Indígena**, experimente estes 6 testes (todos funcionam **mesmo desconectado da internet**):

1. **Consultar o dicionário Bororo (`▤`):** na Nova Aba ou no painel lateral, digite `adugo`, `bapera` ou `onça`. Veja a definição, pronúncia IPA, divisão morfológica e até **5 exemplos reais** do corpus CorBo (com filtro por tipo de texto: escolar, documental, etnobotânica, narrativas).
2. **Trocar para Inglês (`PT` → `EN`):** no seletor `PT / EN` da barra superior, mude para `EN` e pesquise `jaguar` ou `seed` — o navegador encontra os verbetes em Bororo sem precisar reiniciar.
3. **Testar a Tradução Assistida (`⇄`):** abra o botão `⇄` e digite uma frase em Bororo ou português para ver a sugestão por memória de tradução, a glosa palavra a palavra (lema, morfologia e sentidos pelo uso no corpus) e frases semelhantes do corpus.
4. **Explorar a Oficina Escolar e gerar PDF A4:** na Nova Aba, clique em **Trilhas de aprendizagem** ou **Oficina de escrita**, escreva no caderno ou faça uma atividade e clique em **Salvar PDF** (folha em branco ou preenchida).
5. **Usar o Teclado Virtual (`⌨`) e comandos (`/`):** ative `⌨` para inserir letras acentuadas do Bororo; na barra de endereço, digite `/buscar adugo` ou `/nova aba`.
6. **Selecionar palavras em sites reais:** com internet, abra qualquer site, selecione uma palavra na página e veja a consulta instantânea no painel lateral.

---

## Encontrou um bug ou tem uma sugestão?

Sua experiência no teste ajuda muito o projeto!
- [Relatar um problema ou sugestão](https://github.com/renato0503/navegador-indigena/issues/new?template=bug_report.md)
- [Propor uma nova língua indígena](https://github.com/renato0503/navegador-indigena/issues/new?template=language_request.md)

---

## Governança, Créditos e Licenças

- **Coordenação:** Renato Rosa
- **Dados Bororo embutidos:** *CorBo: Corpus da Língua Bororo* (`v0.11.0`, DOI [`10.5281/zenodo.12110451`](https://doi.org/10.5281/zenodo.12110451)), organizado por **Fabrício Ferraz Gerardi** (`LanguageStructure`), sob licença **CC BY 4.0**. A obra restrita *Pão Kurirewu Bataru* (`CC BY-NC-ND 4.0`) é estritamente excluída.
- **Soberania de dados (CLPI/FPIC & CARE):** traduções de interface em línguas indígenas só entram após revisão de falantes nativos; acervos comunitários externos dependem de consentimento documentado.
- **Recursos abertos complementares:** [Teclado Bororo para Keyman (MIT)](keyboards/bororo/README.md) · [Dados básicos Unicode CLDR (`bor.xml`)](cldr/README.md).
- **Motor de tradução assistida:** `tradutor_bororo`, de Fabrício Ferraz Gerardi (`LanguageStructure`), commit `04d8e8b`; código sob **GNU AGPL-3.0-or-later** ([LICENSE-tradutor-bororo.txt](LICENSE-tradutor-bororo.txt) · código-fonte em [tradutor-bororo/](tradutor-bororo/)) e dados derivados do CorBo sob **CC BY 4.0**. Funciona offline por recuperação no corpus, sem modelo de linguagem.
- **Licença do software:** MIT para o aplicativo; o componente de tradução assistida é AGPL-3.0-or-later ([LICENSE](LICENSE) · [CREDITS.md](CREDITS.md)).
