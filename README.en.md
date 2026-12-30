<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme-banner-en-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme-banner-en-light.png">
    <img alt="Navegador Indígena — Open-source offline-first desktop browser for Brazilian Indigenous languages" src="assets/readme-banner-en-dark.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://renato0503.github.io/navegador-indigena/"><strong>⬇ Download Page</strong></a> ·
  <a href="https://github.com/renato0503/navegador-indigena/releases/latest"><strong>Latest Release (v0.2.0)</strong></a> ·
  <a href="https://github.com/renato0503/navegador-indigena/issues"><strong>Send Feedback</strong></a>
</p>

<p align="center">
  <a href="README.md">Português</a> ·
  <strong>English</strong> ·
  <a href="README.bor.md">Bororo (bor)</a> ·
  <a href="README.ter.md">Terena (ter)</a>
</p>

---

**Navegador Indígena** is a free, open-source, **offline-first** desktop web browser built for Brazilian Indigenous languages — supporting **Portuguese (`pt`) ↔ Indigenous** and **English (`en`) ↔ Indigenous**, starting with **Bororo (`bor`)** and laying the foundation for **Terena (`ter`)**.

## How to download and install (Windows)

1. **Installer (recommended, no admin rights required):** download **[NavegadorIndigena-0.2.0-win-x64.exe](https://github.com/renato0503/navegador-indigena/releases/latest/download/NavegadorIndigena-0.2.0-win-x64.exe)** and run it. If Windows SmartScreen appears, click **More info → Run anyway** (you can verify the file against `SHA256SUMS.txt`).
2. **Portable ZIP (USB-ready, no installation):** download **[NavegadorIndigena-0.2.0-win-x64.zip](https://github.com/renato0503/navegador-indigena/releases/latest/download/NavegadorIndigena-0.2.0-win-x64.zip)**, extract it, and run **`Navegador Indígena.exe`**.
3. **Offline language pack:** `bor.nipack` can be imported without internet in **Settings → Language packs → Import pack (.nipack)**.
4. **Linux and macOS:** [AppImage](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-linux-x86_64.AppImage) · [.deb](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-linux-amd64.deb) · macOS [Intel .dmg](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-mac-x64.dmg) · [Apple Silicon .dmg](https://github.com/renato0503/navegador-indigena/releases/download/v0.2.0/NavegadorIndigena-0.2.0-mac-arm64.dmg).

## Quick test checklist (works offline)

1. Switch the top-bar bridge selector from `PT` to `EN`.
2. Search `jaguar`, `seed`, `adugo`, or `bapera` in the dictionary (`▤`) to explore definitions, morphology and up to 5 real parallel corpus examples.
3. Try **Assisted translation (`⇄`)** for a translation-memory suggestion, word-by-word glosses (lemma, morphology and corpus-ordered meanings) and similar corpus sentences.
4. Open **Learning paths** or **Writing workshop** on the New Tab and test **Save PDF** (A4 blank or filled worksheet).
5. Try the built-in **Virtual keyboard (`⌨`)** and slash commands (`/new tab`, `/buscar adugo`).

Found a bug or want to share feedback? [Open an issue](https://github.com/renato0503/navegador-indigena/issues).

## Credits & Licenses

- **Coordination:** Renato Rosa
- **Bororo data:** *CorBo: Corpus da Língua Bororo* (`v0.11.0`, DOI [`10.5281/zenodo.12110451`](https://doi.org/10.5281/zenodo.12110451)) by Fabrício Ferraz Gerardi (`LanguageStructure`), **CC BY 4.0**.
- **Assisted translation engine:** `tradutor_bororo` by Fabrício Ferraz Gerardi (`LanguageStructure`), commit `04d8e8b`; code under **GNU AGPL-3.0-or-later** ([LICENSE-tradutor-bororo.txt](LICENSE-tradutor-bororo.txt) · source in [tradutor-bororo/](tradutor-bororo/)) and CorBo-derived data under **CC BY 4.0**. It works offline by corpus retrieval, without a language model.
- **Software:** MIT License for the application; the assisted translation component is AGPL-3.0-or-later ([LICENSE](LICENSE) · [CREDITS.md](CREDITS.md)).
