# Zhongliang (Douglas) Zhou — Academic homepage

A dependency-free static academic portfolio for GitHub Pages. The generated `index.html` is fully self-contained (HTML/CSS/JS); no npm installation, build service, secrets or database are needed. It includes responsive navigation, publication filters, a light/dark theme, semantic markup, print styling and public academic profile links.

## Edit locally
1. Edit `publications.json` for bibliography updates.
2. Edit `generate.py` for biography, research areas, news, design or profile image.
3. Run `python3 generate.py` and open `index.html` in a browser.
4. Commit the regenerated `index.html`, and push to the Pages publishing branch.

To use a local headshot, replace the remote photo URL in `generate.py` with a relative filename such as `portrait.jpg` and include the image in the repository. The current image points to the original public Google Sites image and falls back to initials if unavailable.

## Publish on GitHub Pages
- Create the public repository `Douglas2Code.github.io`, unless it already exists; inspect existing content before modifying it.
- Upload `index.html`, `.nojekyll`, `generate.py`, `publications.json` and `README.md` to the main branch, preserving unrelated files.
- In Settings → Pages, choose Deploy from a branch, main, /(root).
- Check that the deployment succeeds and `https://douglas2code.github.io/` loads the website.

## Custom domain
Do not change the existing Google Sites DNS until the GitHub preview is ready. Keep Google Sites published as a rollback option. First verify ownership in GitHub account Settings → Pages using the TXT record GitHub supplies. Then configure the repository’s Pages custom domain as `www.zhongliangzhou.com`. At the authoritative DNS provider, change only the www website CNAME from its current value to `douglas2code.github.io`. Preserve every unrelated DNS record, including mail, verification, and TXT. If the bare domain should also resolve to GitHub, configure apex A/AAAA or ALIAS per GitHub documentation, taking care to preserve any existing redirect arrangement. Confirm both domains and enable Enforce HTTPS when available. DNS and certificate provisioning may take time.

Official instructions: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site

## Public source notes (initial version, 2026-12-16)
- Existing website: https://www.zhongliangzhou.com/
- Google Scholar profile: https://scholar.google.com/citations?user=Lq_tHEsAAAAJ&hl=en
- LinkedIn public profile and public posts: https://www.linkedin.com/in/zhongliang-douglas-zhou-ph-d-330449192
- Scholar-indexed new work discovered from public search results (direct live Google Scholar access was blocked; no citation counts or h-index were copied): https://newx.sg/scholar/Lq_tHEsAAAAJ
- Recent work: https://arxiv.org/abs/2609.32185 and https://arxiv.org/abs/2607.12278
- WACV accepted list: https://wacv.thecvf.com/Conferences/2027/AcceptedPapers
- PathVisions26 public program: https://digitalpathologyassociation.org/speakers/show/id/221/agenda/6
- ISBI abstracts/DOIs: https://arxiv.org/abs/2601.12150 and https://arxiv.org/abs/2601.12233
- Older bibliography records were migrated from the existing site. Some older entries retain abbreviated author names, and links without verified publishers go to a Scholar title search. Please verify author order, equal-contribution annotations and older metadata against your full Scholar export.
- Employment and education dates are not shown where the legacy website and other context do not agree; no unpublished projects or internal enterprise details appear.
