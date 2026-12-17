# Zhongliang Zhou — Academic website

A static adaptation of the official [al-folio](https://github.com/alshedivat/al-folio) academic theme (MIT). The upstream compiled CSS is vendored from the al-folio demo at gh-pages commit `987540f5a0fba5207f01f59e85dff02a856a3743`. The site preserves the existing GitHub Pages branch publishing configuration and custom domain, without a Ruby/Jekyll build dependency.

## Update
- Edit `publications.json` for publications.
- Edit `generate.py` for profile information, news, research, and CV.
- Run `python3 generate.py` and commit the regenerated HTML.
- Add your original LinkedIn portrait as `assets/img/profile.jpg`; the homepage automatically displays it when present. No substitute image is used.
- Keep `CNAME` and `.nojekyll` in the root.

The theme's original notice is included in `LICENSE-al-folio.txt`.

## Research figure previews

`projects.json` configures project and publication previews. Figures are rendered from the public PDFs at their original aspect ratio; the complete original figure is retained and displayed on a white canvas. Each figure links to its source and the applicable license. The two ISBI 2026 preprints are CC BY-NC-ND 4.0; the Nature Communications paper is CC BY 4.0. Figure assets are under `assets/img/projects/`. No rights to the figures are granted by the theme's MIT license.
