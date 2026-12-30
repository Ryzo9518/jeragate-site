# jeragate.co.za

The public website of JeraGate (Pty) Ltd. Plain HTML, CSS and JavaScript.

`python3 tools/build.py` writes `index.html`, `checklist/index.html`, `404.html`, `sitemap.xml`, `robots.txt` and `llms.txt`.

Every push to `main` deploys to GitHub Pages through `.github/workflows/pages.yml`. Pull requests run Playwright and Lighthouse CI.

Local preview: `python3 -m http.server 8080` from this directory, then open http://localhost:8080.

Shared family tokens live in `assets/tokens.css` and are documented in `docs/design-tokens.md`.
