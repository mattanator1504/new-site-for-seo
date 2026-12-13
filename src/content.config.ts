import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const faq = z.object({ q: z.string(), a: z.string() });
const titled = z.object({ h2: z.string(), body: z.string() });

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
    faqH2: z.string().default('Questions people ask'),
    faqs: z.array(faq),
    cta: z.object({ h2: z.string(), text: z.string() }),
  }),
});

export const collections = { landing, blog };
