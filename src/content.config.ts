import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const faq = z.object({ q: z.string(), a: z.string() });
/** An explainer graphic beside a section (src/components/fig/), filled with that page's local data. */
const search = z.object({ q: z.string(), page: z.string() });
const figure = z.discriminatedUnion('type', [
  z.object({ type: z.literal('pages'), searches: z.array(search).min(3).max(6) }),
  z.object({ type: z.literal('firstscreen'), name: z.string(), headline: z.string(), line: z.string(), jobs: z.string().optional() }),
  z.object({ type: z.literal('fit'), examples: z.tuple([z.string(), z.string(), z.string(), z.string()]) }),
  z.object({ type: z.literal('serp'), query: z.string(), page: z.string() }),
  z.object({ type: z.literal('matrix'), searches: z.array(z.object({ q: z.string(), demand: z.number().min(1).max(5), competition: z.number().min(1).max(5) })).min(4).max(7) }),
  z.object({ type: z.literal('months') }),
  z.object({ type: z.literal('mapbox'), category: z.string(), wrong: z.string(), near: z.string(), far: z.string() }),
]);
const titled = z.object({ h2: z.string(), body: z.string(), figure: figure.optional() });

/** City and service landing pages (brief §6). One YAML file each; the file name is the URL. */
const landing = defineCollection({
  loader: glob({ pattern: '*.yaml', base: './src/content/landing' }),
  schema: z.object({
    kind: z.enum(['web', 'seo']),
    /** "za" (default) shows rand prices, hosting and price schema; "intl" leaves them out and uses `facts`. */
    market: z.enum(['za', 'intl']).default('za'),
    facts: z.array(z.string()).optional(),
    keyword: z.string(),
    title: z.string().min(20).max(65),
    description: z.string().min(110).max(165),
    h1: z.string(),
    ogTitle: z.string(),
    navName: z.string(),
    /** The city or area the page is for, as people say it ("Cape Town"). The country itself for a nationwide page. */
    place: z.string(),
    /** Groups the page on /locations. */
    country: z.string().default('South Africa'),
    /** Link text on /locations and in related links, when "Websites in <place>" doesn't fit (a topic page). */
    linkName: z.string().optional(),
    serviceName: z.string(),
    areas: z.array(z.string()),
    areaType: z.string().default('City'),
    lede: z.string(),
    search: z.object({ query: z.string(), title: z.string() }),
    answer: z.string(),
    glanceCaption: z.string(),
    glance: z.array(z.object({ label: z.string(), value: z.string() })),
    problem: titled,
    proofIntro: z.string().optional(),
    monthly: titled.optional(),
    pricesH2: z.string().optional(),
    sections: z.array(titled),
    faqH2: z.string(),
    faqs: z.array(faq),
    related: z.array(z.string()).default([]),
    cta: z.object({ h2: z.string(), text: z.string() }),
    updated: z.string().optional(),
  }),
});

/** Blog posts: Markdown body, the short answer and FAQs in the front matter. */
const blog = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/blog' }),
  schema: z.object({
    keyword: z.string(),
    title: z.string().min(20).max(65),
    description: z.string().min(110).max(165),
    h1: z.string(),
    summary: z.string(),
    published: z.string(),
    updated: z.string(),
    answer: z.string(),
    /** za: a South African post (en-ZA). */
    market: z.enum(['za', 'intl']).default('intl'),
    faqH2: z.string().default('Questions people ask'),
    faqs: z.array(faq),
    cta: z.object({ h2: z.string(), text: z.string() }),
  }),
});

/** Case studies at /work/<slug>: the file name is a project slug in PROJECTS (src/data/offer.ts).
 * Markdown body; the facts strip, lede and closing band in the front matter. */
const work = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/work' }),
  schema: z.object({
    keyword: z.string(),
    title: z.string().min(20).max(65),
    description: z.string().min(110).max(165),
    h1: z.string(),
    lede: z.string(),
    /** One line for the tile and the ItemList on /work. */
    summary: z.string(),
    facts: z.array(z.tuple([z.string(), z.string()])).min(2).max(4),
    /** Show the Silver Solutions Search Console panel after the body. */
    gsc: z.boolean().default(false),
    published: z.string(),
    updated: z.string(),
    cta: z.object({ h2: z.string(), text: z.string() }),
  }),
});

export const collections = { landing, blog, work };
