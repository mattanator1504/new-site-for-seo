import type { APIRoute } from 'astro';
import { SITE_URL } from '../data/offer';

// Allow everyone; AI crawlers are named so the intent is explicit.
const BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'Bingbot'];

export const GET: APIRoute = () =>
  new Response('User-agent: *\nAllow: /\n\n' + BOTS.map((b) => `User-agent: ${b}\nAllow: /\n\n`).join('') + `Sitemap: ${SITE_URL}/sitemap.xml\n`);
