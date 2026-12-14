import { getCollection, type CollectionEntry } from 'astro:content';
import { CORE } from '../data/core';
import { OG_SUB, OG_SUB_BLOG, OG_SUB_ZA } from '../data/offer';
import { TODAY } from './site';
import type { PageMeta } from './types';

export type Landing = CollectionEntry<'landing'>;
export type Post = CollectionEntry<'blog'>;
export type Study = CollectionEntry<'work'>;

export function landingMeta(e: Landing): PageMeta {
  const p = e.data;
  const seo = p.kind === 'seo';
  return {
    path: '/' + e.id, title: p.title, description: p.description, h1: p.h1, ogTitle: p.ogTitle,
    keyword: p.keyword, priority: '0.9', updated: p.updated ?? TODAY, faqs: p.faqs, market: p.market,
    nav: seo ? '/seo' : '/websites',
    service: { name: p.serviceName, type: seo ? 'Search engine optimisation' : 'Website design', areas: p.areas, areaType: p.areaType },
    ogSub: p.market === 'za' && !e.id.includes('seo') ? OG_SUB_ZA : OG_SUB,
  };
}

export function postMeta(e: Post): PageMeta {
  const p = e.data;
  return {
    path: '/blog/' + e.id, title: p.title, description: p.description, h1: p.h1, keyword: p.keyword,
    priority: '0.7', updated: p.updated, faqs: p.faqs, nav: '/blog', pageType: 'WebPage',
    post: { published: p.published, updated: p.updated }, summary: p.summary, ogSub: OG_SUB_BLOG, market: p.market,
  };
}

export function studyMeta(e: Study): PageMeta {
  const p = e.data;
  return {
    path: '/work/' + e.id, title: p.title, description: p.description, h1: p.h1, keyword: p.keyword,
    priority: '0.6', updated: p.updated, nav: '/work', summary: p.summary, ogSub: OG_SUB,
    study: { slug: e.id, published: p.published },
  };
}

const byId = <T extends { id: string }>(a: T, b: T) => a.id.localeCompare(b.id);
export const landings = async () => (await getCollection('landing')).sort(byId);
export const posts = async () => (await getCollection('blog')).sort(byId);
export const studies = async () => (await getCollection('work')).sort(byId);

/** Every page, in sitemap order. Throws if a primary keyword is used twice. */
export async function allPages(): Promise<PageMeta[]> {
  const pages = [
    ...(await landings()).map(landingMeta),
    ...(await posts()).map(postMeta),
    ...(await studies()).map(studyMeta),
    ...Object.values(CORE),
  ];
  const used = new Map<string, string>();
  for (const p of pages) {
    if (!p.keyword) continue;
    if (used.has(p.keyword)) throw new Error(`keyword '${p.keyword}' used twice: ${used.get(p.keyword)} and ${p.path}`);
    used.set(p.keyword, p.path);
  }
  return pages;
}

/** How a landing page is named in links: by what it is and where ("Websites in Durban",
 * "SEO in Cape Town"), never by its keyword title. */
export function landingLink(e: Landing): string {
  const p = e.data;
  return p.linkName ?? `${p.kind === 'seo' ? 'SEO' : 'Websites'} in ${p.place}`;
}

/** Landing pages by country, for /locations: countries A–Z, website pages before SEO pages. */
export async function landingsByCountry(): Promise<[string, Landing[]][]> {
  const by = new Map<string, Landing[]>();
  for (const e of await landings()) by.set(e.data.country, [...(by.get(e.data.country) ?? []), e]);
  const order = (e: Landing) => (e.data.kind === 'web' ? 0 : 1) + (e.data.linkName ? 2 : 0);
  return [...by.entries()].sort(([a], [b]) => a.localeCompare(b))
    .map(([c, es]) => [c, es.sort((x, y) => order(x) - order(y) || x.data.place.localeCompare(y.data.place))]);
}

export function ogPath(p: PageMeta): string {
  return `/assets/img/og/${p.path.replace(/^\/|\/$/g, '').replace(/\//g, '-') || 'home'}.png`;
}
