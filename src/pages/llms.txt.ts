import type { APIRoute } from 'astro';
import { EMAIL, ORG_DESCRIPTION, PACKAGES, TERMS, WHATSAPP } from '../data/offer';
import { allPages } from '../lib/pages';
import { urlFor } from '../lib/site';

export const GET: APIRoute = async () => {
  const pages = (await allPages()).filter((p) => !p.noindex);
  const L = [
    '# Renovo Studio', '', `> ${ORG_DESCRIPTION}`, '',
    'Renovo Studio is a web design and SEO agency for B2B and B2C businesses, founded by Matthew Rissik and based in Cape Town. It works remotely with clients anywhere; so far in the US and South Africa.', '',
    '## Prices for South African businesses', '', 'Rand prices for South African clients only. Businesses elsewhere get a fixed quote before any work starts.', '',
    ...PACKAGES.map((p) => `- ${p.name}: ${p.price} (${p.time})`), `- ${TERMS}`, '',
    '## Pages', '',
    ...pages.map((p) => `- [${p.h1}](${urlFor(p.path)}): ${p.description}`),
    '', '## Contact', '', `- Email: ${EMAIL}`, ...(WHATSAPP ? [`- WhatsApp: +${WHATSAPP}`] : []),
  ];
  return new Response(L.join('\n') + '\n');
};
