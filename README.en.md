<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="media-kit/banners/readme-banner-en-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="media-kit/banners/readme-banner-en-light.png">
    <img alt="Navegador Indígena — Open-source offline-first desktop browser for Brazilian Indigenous languages" src="media-kit/banners/readme-banner-en-dark.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://renato0503.github.io/navegador-indigena/"><strong>Download Page</strong></a> ·
  <a href="https://github.com/renato0503/navegador-indigena/releases"><strong>Releases</strong></a> ·
  <a href="media-kit/README.md"><strong>Media Kit</strong></a>
</p>

<p align="center">
  <a href="README.md">Português</a> ·
  <strong>English</strong> ·
  <a href="README.bor.md">Bororo (bor)</a> ·
  <a href="README.ter.md">Terena (ter)</a>
</p>

---

**Navegador Indígena** is an open-source, non-commercial, **offline-first** desktop web browser built to support everyday, school, and community use of Brazilian Indigenous languages.

It supports bidirectional **Portuguese (`pt`) ↔ Indigenous languages** and **English (`en`) ↔ Indigenous languages**, starting with **Bororo (`bor`)** and laying the foundation for **Terena (`ter`)**, **Enawenê-Nawê (`enw`)**, **Haliti-Paresi (`pab`)**, and **Xavante (`xav`)**.

## Downloads

Get the latest installers from the **[Download Page](https://renato0503.github.io/navegador-indigena/)** or **[GitHub Releases](https://github.com/renato0503/navegador-indigena/releases)**:

- **Windows (x64):** per-user NSIS installer (`.exe`, no admin rights required) & portable `.zip`
- **Linux (x64):** `.AppImage` & `.deb`
- **macOS:** `.dmg` (`arm64` & `x64`)
- **Offline school updates:** standalone `.nipack` language packs verified by SHA-256 (`SHA256SUMS.txt` included in every release)

## Highlights

- **Offline dictionary, morphology & parallel examples** powered by *CorBo* (CC BY 4.0), prioritizing school and documentary texts.
- **Bridge language switcher (`PT` / `EN`)** with transparent fallback labels and English → Portuguese bridge lookup (e.g., searching *"jaguar"* finds *adugo*).
- **Learning paths & writing workshop** with local notebook persistence and offline A4 print / PDF export.
- **Virtual keyboard + open MIT Keyman keyboard** ([`keyboards/bororo/`](keyboards/bororo/README.md)) and **Unicode CLDR core data** ([`cldr/bor.xml`](cldr/README.md)).
- **Community governance (FPIC/CLPI & CARE):** zero machine-invented Indigenous UI translations; restricted works (*Pão Kurirewu Bataru*, CC BY-NC-ND 4.0) strictly excluded.

## Brand & Media Kit

All 47 official assets (SVG, PNG, ICO, favicons, flat colors, multicolor, 3D renders, logos and GitHub banners) are available in [`media-kit/`](media-kit/README.md).

## Credits & Licenses

- **Coordination:** Renato Rosa
- **Bororo linguistic data:** *CorBo: Corpus da Língua Bororo* (`v0.11.0`, DOI `10.5281/zenodo.12110451`) by Fabrício Ferraz Gerardi (`LanguageStructure`), **CC BY 4.0**.
- **Software & Media Kit:** **MIT License** ([LICENSE](LICENSE) · [CREDITS.md](CREDITS.md)).
