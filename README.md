# renovostudio.co

Website for Renovo Studio: websites and SEO for small businesses in South Africa and abroad. Built with [Astro](https://astro.build), deployed on Vercel. See `RENOVO-BRIEF.md` and `CLAUDE.md` for the rules.

```sh
npm install
npm run dev       # local preview at http://localhost:4321
npm run build     # static site in dist/
npm run check     # build, then the SEO and copy checks (must report 0 problems)
```

| Where | What |
|---|---|
| `src/data/offer.ts` | Every fact, price and project. Unconfirmed facts are `null` and print as GO-LIVE BLOCKERS. |
| `src/data/core.ts` | Titles, descriptions and FAQs for the core pages |
| `src/pages/` | Core pages (`index`, `websites`, `seo`, `work`, `about`, `contact`, `privacy`, `blog`, `404`), the landing and blog templates, sitemap, robots, llms.txt, RSS and OG images |
| `src/content/landing/` | One YAML file per city or service landing page; the file name is the URL |
| `src/content/blog/` | Blog posts in Markdown |
| `src/components/` | Shared blocks: hero visuals, showcase, Search Console panel, planner, FAQ, enquiry band |
| `src/layouts/Base.astro` | The page shell: meta tags, structured data, header and footer |
| `src/styles/site.css` | The design, inlined into every page |
| `public/assets/` | Fonts, images and work videos, served as they are |
| `tools/check.py` | SEO and copy checks on `dist/` |
| `tools/watermark-cleaner/` | Hidden-character cleaner and stylometry score |

Old URLs are redirected in `vercel.json`, which also tells Vercel to build with Astro.
