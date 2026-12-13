# renovostudio.co

Static site for Renovo Studio: websites and SEO for South African small businesses. See `RENOVO-BRIEF.md` and `CLAUDE.md`.

```sh
python3 tools/build.py    # generate pages from content/
python3 tools/check.py    # must report 0 problems
```

| Folder | What |
|---|---|
| `content/offer.py` | Every fact, price and proof item. Unconfirmed facts are `None`. |
| `content/core.py` | Home, websites, SEO, work, about, contact, privacy, guides index, 404 |
| `content/landing/` | One module per city/service landing page |
| `content/blog/` | Guides |
| `tools/build.py` | Generator (layout, shared blocks, schema, sitemap, robots, llms.txt, OG images) |
| `tools/check.py` | SEO and copy checks |
| `tools/watermark-cleaner/` | Hidden-character cleaner and stylometry score |

Preview locally with any static server that maps `/page` to `page.html` (Vercel does this with `cleanUrls`).
