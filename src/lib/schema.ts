import { EMAIL, ORG_DESCRIPTION, ORG_SAME_AS, PACKAGES, PERSON_SAME_AS, PROJECTS, SEO_PRICE_ZAR, SEO_MIN_TERM, SITE_URL as SITE, WHATSAPP } from '../data/offer';
import { plain } from './markup';
import { ogPath } from './pages';
import { urlFor } from './site';
import type { PageMeta } from './types';

type Node = Record<string, unknown>;

export function schemaGraph(page: PageMeta): Node[] {
  const org: Node = {
    '@type': 'Organization', '@id': SITE + '/#org', name: 'Renovo Studio', url: SITE + '/',
    logo: { '@type': 'ImageObject', '@id': SITE + '/#logo', url: SITE + '/assets/img/renovo-logo.png', caption: 'Renovo Studio' },
    image: { '@id': SITE + '/#logo' }, email: EMAIL, description: ORG_DESCRIPTION,
    founder: { '@id': SITE + '/#matthew' },
    // Based in Cape Town (no street address published); works with businesses in South Africa and abroad.
    address: { '@type': 'PostalAddress', addressLocality: 'Cape Town', addressRegion: 'Western Cape', addressCountry: 'ZA' },
    areaServed: ['Worldwide', { '@type': 'Country', name: 'South Africa' }],
    knowsAbout: ['Website design', 'Search engine optimisation', 'Local SEO', 'Google Business Profile', 'Business website design', 'B2B websites'],
    contactPoint: { '@type': 'ContactPoint', contactType: 'sales', email: EMAIL, availableLanguage: 'en' },
  };
  if (ORG_SAME_AS.length) org.sameAs = ORG_SAME_AS;
  if (WHATSAPP) (org.contactPoint as Node).telephone = '+' + WHATSAPP;
  const person: Node = {
    '@type': 'Person', '@id': SITE + '/#matthew', name: 'Matthew Rissik', jobTitle: 'Founder',
    url: SITE + '/about', image: SITE + '/assets/img/site/matthew-rissik.webp',
    worksFor: { '@id': SITE + '/#org' }, homeLocation: { '@type': 'Place', name: 'Cape Town, South Africa' },
    description: 'Founder of Renovo Studio, a web design and SEO agency in Cape Town.',
    knowsAbout: ['Website design', 'Search engine optimisation', 'Local SEO'],
    sameAs: PERSON_SAME_AS,
  };
  const website: Node = { '@type': 'WebSite', '@id': SITE + '/#website', name: 'Renovo Studio', url: SITE + '/', publisher: { '@id': SITE + '/#org' }, inLanguage: 'en' };
  const url = urlFor(page.path);
  const lang = page.market === 'za' ? 'en-ZA' : 'en';
  const webpage: Node = {
    '@type': page.pageType ?? 'WebPage', '@id': url + '#page', url, name: page.title, description: page.description,
    isPartOf: { '@id': SITE + '/#website' }, inLanguage: lang, about: { '@id': SITE + '/#org' }, dateModified: page.updated,
    primaryImageOfPage: { '@type': 'ImageObject', url: SITE + ogPath(page), width: 1200, height: 630 },
  };
  if (page.pageType === 'AboutPage' || page.pageType === 'ContactPage') webpage.mainEntity = { '@id': SITE + '/#org' };
  const graph: Node[] = [org, person, website, webpage];
  if (page.faqs?.length) {
    graph.push({
      '@type': 'FAQPage', '@id': url + '#faq',
      mainEntity: page.faqs.map(({ q, a }) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: plain(a) } })),
    });
  }
  if (page.service) {
    const sv = page.service;
    const s: Node = {
      '@type': 'Service', '@id': url + '#service', name: sv.name, serviceType: sv.type, description: page.description,
      provider: { '@id': SITE + '/#org' }, url, mainEntityOfPage: { '@id': url + '#page' },
      audience: { '@type': 'BusinessAudience', name: page.market === 'za' ? 'Small businesses' : 'B2B and B2C businesses' },
    };
    if (sv.type !== 'Website design' && SEO_MIN_TERM) s.termsOfService = SEO_MIN_TERM;
    if (sv.areas?.length) s.areaServed = sv.areas.map((a) => ({ '@type': sv.areaType ?? 'City', name: a }));
    // Rand offers only on South African landing pages.
    if (page.market === 'za') {
      if (sv.type === 'Website design') {
        s.offers = PACKAGES.filter((p) => p.amount).map((p) => ({ '@type': 'Offer', name: `Website, ${p.name}`, description: p.what, price: String(p.amount), priceCurrency: 'ZAR', url: url + '#prices', availability: 'https://schema.org/InStock', seller: { '@id': SITE + '/#org' } }));
      } else if (SEO_PRICE_ZAR) {
        s.offers = { '@type': 'Offer', name: 'Monthly SEO', priceCurrency: 'ZAR', url: url + '#prices', availability: 'https://schema.org/InStock', seller: { '@id': SITE + '/#org' }, priceSpecification: { '@type': 'UnitPriceSpecification', minPrice: SEO_PRICE_ZAR, priceCurrency: 'ZAR', unitText: 'MONTH', referenceQuantity: { '@type': 'QuantitativeValue', value: 1, unitCode: 'MON' } } };
      }
    }
    graph.push(s);
  }
  // The work page: the sites we've built. Silver Solutions has no url and is never linked.
  if (page.path === '/work') {
    webpage.mainEntity = { '@id': url + '#projects' };
    graph.push({
      '@type': 'ItemList', '@id': url + '#projects', name: 'Websites built by Renovo Studio', numberOfItems: PROJECTS.length,
      itemListElement: PROJECTS.map((p, i) => ({
        '@type': 'ListItem', position: i + 1,
        item: { '@type': p.url ? 'WebSite' : 'CreativeWork', name: p.name, description: p.note, genre: p.sector, creator: { '@id': SITE + '/#org' }, ...(p.url ? { url: p.url } : {}), ...(p.study ? { subjectOf: { '@id': urlFor('/work/' + p.slug) + '#study' } } : {}) },
      })),
    });
  }
  if (page.list?.length) {
    webpage.mainEntity = { '@id': url + '#list' };
    graph.push({
      '@type': 'ItemList', '@id': url + '#list', numberOfItems: page.list.length,
      itemListElement: page.list.map((it, i) => ({ '@type': 'ListItem', position: i + 1, url: urlFor(it.url), name: it.name })),
    });
  }
  // A case study: an Article about one site we built.
  if (page.study) {
    const p = PROJECTS.find((x) => x.slug === page.study!.slug)!;
    graph.push({
      '@type': 'Article', '@id': url + '#study', headline: page.h1, description: page.description,
      author: { '@id': SITE + '/#org' }, publisher: { '@id': SITE + '/#org' },
      datePublished: page.study.published, dateModified: page.updated, mainEntityOfPage: { '@id': url + '#page' },
      image: SITE + ogPath(page), inLanguage: lang, isPartOf: { '@id': SITE + '/work#page' },
      about: { '@type': p.url ? 'WebSite' : 'CreativeWork', name: p.name, genre: p.sector, creator: { '@id': SITE + '/#org' }, ...(p.url ? { url: p.url } : {}) },
    });
  }
  if (page.post) {
    graph.push({
      '@type': 'BlogPosting', '@id': url + '#post', headline: page.h1, description: page.description,
      author: { '@id': SITE + '/#matthew' }, publisher: { '@id': SITE + '/#org' },
      datePublished: page.post.published, dateModified: page.post.updated, mainEntityOfPage: { '@id': url + '#page' },
      image: SITE + ogPath(page), inLanguage: lang, isPartOf: { '@id': SITE + '/blog#page' },
      about: page.keyword ? { '@type': 'Thing', name: page.keyword } : undefined,
    });
  }
  return graph;
}

export function schemaJson(page: PageMeta): string {
  return JSON.stringify({ '@context': 'https://schema.org', '@graph': schemaGraph(page) }).replace(/<\//g, '<\\/');
}
