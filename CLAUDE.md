# Renovo Studio (renovostudio.co)

**`RENOVO-BRIEF.md` is the authority** (13 Dec 2026). Renovo sells websites to South African small businesses, with SEO alongside. It no longer sells outbound or US B2B work; those case studies 301 to matthewrissik.com/projects.

## Writing
- First person **"I"** for Matthew Rissik (overrides older "we" rules). Never present it as a one-man band (see brief §2).
- **SA/UK spelling**: colour, optimise, enquiry.
- Rules: brief §6 (page anatomy) and §7 (how to write). `content-guide/humour.md` and `voice.md` still apply for tone, **except** where they conflict with the brief: brief wins (voice, spelling, CTAs, length, schema).
- **Facts only from `content/offer.py`.** Unconfirmed facts are `None` there and listed by the build as GO-LIVE BLOCKERS. Never invent clients, reviews, numbers or years in business.
- One primary keyword per page, never reused: `content-guide/used-keywords.md` (generated).
- After writing: apply the `humanizer` skill, then `python3 -I tools/watermark-cleaner/inspect_text.py <file>` and `score_stylometry.py <file> --explain` (exit 1 = rewrite).

## Prices (South African clients only)
- Websites R999 (3–5 pages) and R1,799 (up to 10), custom above that. Hosting R49 a month. SEO from R600 a month. All in `content/offer.py`.
- These rand prices are for SA clients and appear **only on SA pages**. A landing page is SA by default; for a page aimed at anyone else set `"market": "intl"` (and its own `"facts"`), and the build leaves out the price cards, hosting row, rand facts and price schema.
- The platform isn't WordPress and doesn't matter to clients. Never say sites are built on WordPress.

## Building
- Pages are generated. Edit `content/` (core pages in `content/core.py`, landing pages in `content/landing/*.py`, guides in `content/blog/*.py`), never the HTML.
- `python3 tools/build.py` writes every page, `sitemap.xml`, `robots.txt`, `llms.txt`, `feed.xml` and OG images (`assets/img/og/`).
- `python3 tools/check.py` must report **0 problems** (titles, descriptions, H1, canonical, schema, images, links, banned phrases, em dashes, hidden characters).
- Design: `assets/css/site.css` (inlined into every page). Calm, one accent colour (green), no decorative motion. Only the search sketch animates.
- Hosting: Vercel with `cleanUrls`. Old URLs are redirected in `vercel.json`.
