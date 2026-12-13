import { EMAIL, ORG_DESCRIPTION, ORG_SAME_AS, PACKAGES, PERSON_SAME_AS, SEO_PRICE_ZAR, SITE_URL as SITE, WHATSAPP } from '../data/offer';
import { plain } from './markup';
import { ogPath } from './pages';
import { urlFor } from './site';
import type { PageMeta } from './types';

type Node = Record<string, unknown>;

export function schemaGraph(page: PageMeta): Node[] {
  const org: Node = {
    '@type': 'Organization', '@id': SITE + '/#org', name: 'Renovo Studio', url: SITE + '/',
    logo: SITE + '/assets/img/renovo-logo.png', email: EMAIL, description: ORG_DESCRIPTION,
    founder: { '@id': SITE + '/#matthew' },
    knowsAbout: ['Website design', 'Search engine optimisation', 'Local SEO', 'Google Business Profile'],
  };
  if (ORG_SAME_AS.length) org.sameAs = ORG_SAME_AS;
  if (WHATSAPP) org.contactPoint = { '@type': 'ContactPoint', contactType: 'sales', telephone: '+' + WHATSAPP, email: EMAIL, availableLanguage: 'en' };
  const person: Node = {
    '@type': 'Person', '@id': SITE + '/#matthew', name: 'Matthew Rissik', jobTitle: 'Founder',
    url: SITE + '/about', image: SITE + '/assets/img/site/matthew-rissik.webp',
    worksFor: { '@id': SITE + '/#org' }, homeLocation: { '@type': 'Place', name: 'Cape Town, South Africa' },
    sameAs: PERSON_SAME_AS,
  };
  const website: Node = { '@type': 'WebSite', '@id': SITE + '/#website', name: 'Renovo Studio', url: SITE + '/', publisher: { '@id': SITE + '/#org' }, inLanguage: 'en-ZA' };
  const url = urlFor(page.path);
  const webpage: Node = {
    '@type': page.pageType ?? 'WebPage', '@id': url + '#page', url, name: page.title, description: page.description,
    isPartOf: { '@id': SITE + '/#website' }, inLanguage: 'en-ZA', about: { '@id': SITE + '/#org' }, dateModified: page.updated,
  };
  const graph: Node[] = [org, person, website, webpage];
  if (page.faqs?.length) {
    graph.push({
      '@type': 'FAQPage', '@id': url + '#faq',
      mainEntity: page.faqs.map(({ q, a }) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: plain(a) } })),
    });
  }
  if (page.service) {
    const sv = page.service;
    const s: Node = { '@type': 'Service', '@id': url + '#service', name: sv.name, serviceType: sv.type, provider: { '@id': SITE + '/#org' }, url };
    if (sv.areas?.length) s.areaServed = sv.areas.map((a) => ({ '@type': sv.areaType ?? 'City', name: a }));
    // Rand offers only on South African landing pages.
    if (page.market === 'za') {
      if (sv.type === 'Website design') {
        s.offers = PACKAGES.filter((p) => p.amount).map((p) => ({ '@type': 'Offer', name: p.name, price: String(p.amount), priceCurrency: 'ZAR' }));
      } else if (SEO_PRICE_ZAR) {
        s.offers = { '@type': 'Offer', priceCurrency: 'ZAR', priceSpecification: { '@type': 'UnitPriceSpecification', minPrice: SEO_PRICE_ZAR, priceCurrency: 'ZAR', unitText: 'MONTH' } };
      }
    }
    graph.push(s);
  }
  if (page.post) {
    graph.push({
      '@type': 'BlogPosting', '@id': url + '#post', headline: page.h1, description: page.description,
      author: { '@id': SITE + '/#matthew' }, publisher: { '@id': SITE + '/#org' },
      datePublished: page.post.published, dateModified: page.post.updated, mainEntityOfPage: { '@id': url + '#page' },
      image: SITE + ogPath(page), inLanguage: 'en-ZA',
    });
  }
  return graph;
}

export function schemaJson(page: PageMeta): string {
  return JSON.stringify({ '@context': 'https://schema.org', '@graph': schemaGraph(page) }).replace(/<\//g, '<\\/');
}
