# Renovo Studio (renovostudio.co)

**`RENOVO-BRIEF.md` is the authority** (13 Dec 2026), except where the owner has since overruled it. Renovo sells websites and SEO to **B2B and B2C businesses anywhere** (owner, 14 Dec 2026: not "small businesses" on the core pages). The South African landing pages still speak to SA small businesses (R999 sites). It no longer sells outbound; those case studies 301 to matthewrissik.com/projects.

## Writing
- **"We", never "I".** Renovo Studio is an agency (owner's instruction, 13 Dec 2026; this overrides the brief's "I" rule). Matthew Rissik is named as founder in the third person (About page, note signature, author byline). Search phrases customers type, like "near me", stay as they are. Never present it as a one-man band.
- **SA/UK spelling**: colour, optimise, enquiry.
- Rules: brief §6 (page anatomy) and §7 (how to write). `content-guide/humour.md` and `voice.md` still apply for tone, **except** where they conflict with the brief: brief wins (voice, spelling, CTAs, length, schema).
- **Facts only from `src/data/offer.ts`.** Unconfirmed facts are `null` there and listed by the build as GO-LIVE BLOCKERS. Never invent clients, reviews, numbers or years in business.
- One primary keyword per page, never reused: `content-guide/used-keywords.md` (generated).
- After writing: apply the `humanizer` skill, then `python3 -I tools/watermark-cleaner/inspect_text.py <file>` and `score_stylometry.py <file> --explain` (exit 1 = rewrite).

## Prices (South African city pages only)
- Websites R999 (3–5 pages) and R1,799 (up to 10), custom above that. Hosting is free while the client stays with Renovo. SEO from R600 a month. All in `src/data/offer.ts`.
- Renovo sells to businesses anywhere, so the **core pages (home, websites, SEO, work, about, contact) carry no prices and aren't aimed at South Africa** (owner, 14 Dec 2026): no SA city chips, no "rand prices are on the city pages" lines, no SA suburbs in examples. They say "fixed price, agreed before any work starts". The SA landing pages are linked from the footer ("Websites in South Africa", "SEO in South Africa") and use `lang="en-ZA"`; everything else is `en`.
- Rand prices appear only on South African landing pages (`src/content/landing/*.yaml`, `market: za`, the default) and the SA cost guide. For a landing page aimed at anyone else set `market: intl` (and its own `facts`); the build then leaves out the price cards, hosting row, rand facts and price schema.
- The platform isn't WordPress and doesn't matter to clients. Never say sites are built on WordPress.

## Work
- Projects come from matthewrissik.com/projects and live in `PROJECTS` in `src/data/offer.ts`: logo tiles (`public/assets/img/work/<slug>-card.webp`) and, for `preview: true`, a screenshot of the live site (`<slug>-preview.webp`). Never link Silver Solutions.
- Projects with `video: true` have `public/assets/video/<slug>.mp4` (the live site scrolling, from matthewrissik.com/videos/<slug>/video.mp4) and a poster `<slug>-preview.webp` (a settled frame from the video, not one mid-animation). Featured previews autoplay when in view; tiles play on hover, or in view on touch screens. Nothing plays with reduced motion.

## Building
- Built with **Astro** (static output to `dist/`, deployed by Vercel). Core pages are `src/pages/*.astro` (their titles, descriptions and FAQs in `src/data/core.ts`); landing pages are YAML in `src/content/landing/` (the file name is the URL, schema in `src/content.config.ts`); blog posts are Markdown in `src/content/blog/`. Shared blocks are `src/components/`, the page shell is `src/layouts/Base.astro`, and structured data is `src/lib/schema.ts`.
- Content strings in YAML and FAQs use the small markup in `src/lib/markup.ts`: paragraphs, `##`/`###`, `-` and `1.` lists, `|` tables, `**bold**`, `[links](url)`.
- `npm run build` writes every page, `sitemap.xml`, `robots.txt`, `llms.txt`, `feed.xml` and the OG images (`/assets/img/og/*.png`, drawn at build time in `src/pages/assets/img/og/[slug].png.ts`), refreshes `content-guide/used-keywords.md`, fails on a reused keyword, and prints the GO-LIVE BLOCKERS.
- `npm run check` (build, then `python3 tools/check.py` on `dist/`) must report **0 problems** (titles, descriptions, H1, canonical, schema, images, links, banned phrases, em dashes, hidden characters).
- Design: `src/styles/site.css` (inlined into every page). Layout is fluid: content is capped at 1760px with a gutter of 7vw (20–128px) each side, and the header has the same gutter, and the root font size scales with it (16px on phones up to 19px). Reading text is capped at 60ch. No breadcrumbs. Light studio look (owner asked for a new look, 13 Dec 2026, inspired by filatov.design): cool grey-green paper (`--bg #eceeea`), ink text, one green accent, hairline rules, no dark hero. Onest for all reading text and large regular-weight headings set tight; Azeret Mono only for small capital labels (nav, buttons, table heads, facts, footer headings), never below 12.8px. Pill buttons: ink, green on hover. The closing band is a quiet grey band with a white form. Hero visuals must be in view on arrival (beside the headline on desktop, right under the buttons on mobile): website pages show the phone journey (`Journey.astro`: chat on day 1, site built, live, a customer calls), SEO pages show the Google results page (`SeoVisual.astro`). The owner chose these over the browser renovation and growth chart; don't swap them back. Each has a pause button and a still frame for reduced motion. Keep it clearly different from deangouldingwebsites.co.za (it was a reference for copy tone and motion only): no Manrope, no logo/review strip under the hero, no numbered "how it works" columns, no photo-beside-text "who you’ll deal with" block, no dark closing band with a button. Renovo’s own blocks (in `src/components/`): `Showcase` (work shown big in browser frames, scrolling the live site, linked to it), `GscPanel` (the Silver Solutions proof styled as a Search Console panel), `PanelsBlock` (two services), `ProofBlock`, `StepsBlock` (calendar planner: Day 1–3, or week/month for SEO), `NoteBlock` (a signed note from Matthew), `CtaBand` (closes with a two-field enquiry form). The articles section is called "Blog", never "Guides".
- Hosting: Vercel with `cleanUrls`. Old URLs are redirected in `vercel.json`.

## Design polish rules (impeccable)
- No eyebrow labels above headings, no section numbers, no unicode glyphs as icons (use the SVG `ICON_ARROW` / `ICON_EXT`).
- Text contrast at least 4.5:1; body text at least 12.8px; multi-line text line-height at least 1.3 (display headings excepted).
- Check with `~/.claude/skills/impeccable/scripts/impeccable detect --no-advisory <url>` at desktop and `--viewport 390x844`.
