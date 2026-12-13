import type { APIRoute } from 'astro';
import { SITE_URL } from '../data/offer';
import { esc } from '../lib/markup';
import { postMeta, posts } from '../lib/pages';
import { urlFor } from '../lib/site';

export const GET: APIRoute = async () => {
  const items = (await posts()).map(postMeta).map((p) =>
    `<item><title>${esc(p.h1)}</title><link>${urlFor(p.path)}</link><guid>${urlFor(p.path)}</guid><description>${esc(p.description)}</description><pubDate>${new Date(p.post!.published).toUTCString()}</pubDate></item>`).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Renovo Studio blog</title><link>${SITE_URL}/blog</link><description>Articles for small business owners about websites and Google.</description><language>en-za</language>${items}</channel></rss>\n`, { headers: { 'Content-Type': 'application/rss+xml' } });
};
