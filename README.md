# Eshan Hussain portfolio

Static personal site for Eshan Hussain. Shared project context lives in [`context/`](context/README.md).

## Preview

```bash
python3 scripts/preview.py
```

Then open http://127.0.0.1:8080/

The preview server applies the security headers from `_headers`. A plain static server also works, but it will not send those headers:

```bash
python3 -m http.server 8080
```

## Pages

- `/` or `index.html` — intro
- `/projects.html` — projects
- `/youtube.html` — YouTube and official work
- `/content.html` — books, manga, and videos

## Deploy

Cloudflare Pages can serve this repository as a static site with no build step. Set the output directory to the repository root. Pages will read `_headers` automatically.

## Edit content

- Intro lines, video placeholder, and transcript: `index.html`
- Projects and school projects: `projects.html`
- Channel copy, recent video placeholders, and official work: `youtube.html`
- Content list and filters: `content.html`

Placeholders are marked in yellow dashed labels. Do not invent titles, jobs, or stats when replacing them.
