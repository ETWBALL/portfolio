# Project context

## Overview

This repository is Eshan Hussain's personal portfolio website. It is a first-draft static site in a playful notebook style: graph-paper background, thick outlines, offset shadows, marker highlights, and handwritten accent notes.

The site will later be deployed to Cloudflare Pages. It has no server, no forms, and no build step.

## Technology stack

- Plain HTML, CSS, and a small amount of vanilla JavaScript
- Self-hosted fonts: Space Grotesk and Caveat (SIL Open Font License files in `fonts/`)
- Cloudflare Pages `_headers` for security headers
- Optional local preview: Python 3 standard library (`scripts/preview.py`)

No frameworks, package manager, bundler, CDNs, trackers, or third-party scripts are used.

## Repository organization

- `index.html` — intro / home page
- `projects.html` — project cards and school projects
- `youtube.html` — YouTube channel, recent video placeholders, official work placeholder
- `content.html` — content list with working All / Books / Manga / Videos filters
- `404.html` — not-found page
- `css/fonts.css` — `@font-face` rules for the self-hosted fonts
- `css/styles.css` — shared notebook layout and page styles
- `js/site.js` — content filters and the intro-video placeholder button
- `fonts/` — woff2 files and OFL license texts
- `assets/favicon.svg` — site icon
- `_headers` — Cloudflare Pages security headers
- `scripts/preview.py` — local static server that applies `_headers`
- `robots.txt` — allow indexing
- `context/` — shared project context

## Code conventions

- Keep the site fully static. Do not add a backend, forms that collect data, secrets, API keys, analytics, or third-party scripts.
- Keep CSS and JS in external files so the Content-Security-Policy can stay strict (`style-src 'self'; script-src 'self'`).
- External links use `rel="noopener noreferrer"`.
- JavaScript must not inject untrusted or data-file HTML with `innerHTML`. Render text with DOM APIs such as `textContent`.
- Placeholders stay clearly marked until real copy, video, transcript, titles, or official-work details are provided. Do not invent jobs, employers, dates, stats, video titles, or content titles.
- Projects and content-list entries live as clearly structured markup in `projects.html` and `content.html`. Copy an existing card or list item to add a new one. Comments in those files show the fields to edit.
- Shared chrome is the notebook top bar (name/logo home link, Projects, YouTube, Content I like, GitHub) and the footer on every page.

## Security

- `_headers` sets a strict Content-Security-Policy (`default-src 'self'`, `frame-ancestors 'none'`, no inline scripts or styles), `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, a restrictive `Permissions-Policy`, and `Strict-Transport-Security`.
- If YouTube embeds are added later, update the CSP in `_headers` before shipping them. Typical additions are `frame-src https://www.youtube-nocookie.com https://www.youtube.com` and `img-src 'self' data: https://i.ytimg.com`. Prefer `youtube-nocookie.com`. Do not add `'unsafe-inline'`. Self-hosted video only needs `media-src 'self'`, which `default-src 'self'` already covers.
- Do not commit personal contact details beyond the public GitHub and YouTube links already used on the site.

## Build, test, and development

No install or build step is required.

Preview with security headers:

```bash
python3 scripts/preview.py
```

Then visit:

- http://127.0.0.1:8080/
- http://127.0.0.1:8080/projects.html
- http://127.0.0.1:8080/youtube.html
- http://127.0.0.1:8080/content.html

A plain server also works for layout checks:

```bash
python3 -m http.server 8080
```

Cloudflare Pages settings: no build command; output directory is the repository root.
