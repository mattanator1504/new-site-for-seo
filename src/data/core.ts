/**
 * Meta and FAQs for the core pages: home, websites, SEO, work, about, contact, privacy, blog, 404.
 * These are read by businesses anywhere, so they carry no prices. The page bodies are in src/pages/.
 */
import { FOOTER_SEO, FOOTER_WEB, OG_SUB } from './offer';
import { TODAY } from '../lib/site';
import type { Faq, PageMeta } from '../lib/types';

const webCities = FOOTER_WEB.filter(([s]) => !s.includes('wordpress'));
const zaWeb = webCities.map(([s, n]) => `[${n.split(' ').at(-1)}](/${s})`).join(', ');
const zaSeo = FOOTER_SEO.map(([s, n]) => `[${n.replace('SEO ', '')}](/${s})`).join(', ');

export const homeFaqs: Faq[] = [
  { q: 'How much does a website cost?', a: 'It depends on how many pages you need. We’ll give you a fixed price before any work starts, so you know exactly what you’re paying. If you’re in South Africa, you’ll find rand pricing on the city pages: ' + zaWeb + '.' },
  { q: 'How long does it take?', a: 'Most sites are ready in 1–3 days once we know what you do, where you work and how customers should get hold of you. Photos and a logo help, but you can send those later.' },
  { q: 'Will our site show up on Google?', a: 'We build every site so Google can understand it, with a page for each service and the areas you work in. We can’t promise a ranking, and nobody honest can. If you want to show up for more searches over time, that’s what [SEO](/seo) is for.' },
  { q: 'Is hosting included?', a: 'Yes. Hosting is free for as long as your site is with us. We set it up as part of the build, so your site goes live the day it’s finished.' },
  { q: 'Do you work with businesses outside South Africa?', a: 'Yes. We’re based in Cape Town and work with clients in South Africa and the US. Everything happens over WhatsApp, email or video calls, so being in a different city or country isn’t a problem.' },
];

export const webFaqs: Faq[] = [
  { q: 'How much does a website cost?', a: 'It depends on how many pages you need. Tell us what you offer and where, and we’ll come back with a fixed price before any work starts. If you’re in South Africa, rand pricing is on the city pages: ' + zaWeb + '.' },
  { q: 'How can it be done in 1–3 days?', a: 'A small business site doesn’t need months. Once you’ve told us what you do and where, we can get on with it. Bigger projects usually drag because of back-and-forth, not the build itself.' },
  { q: 'What do we need to send you?', a: 'Just the basics: what you do, where you work, how customers should contact you, and any photos or a logo you have. We’ll write the text. No photos yet? That’s fine, we can work around it.' },
  { q: 'Will our site show up on Google?', a: 'We build every site so Google can understand it, with a page for each service and the areas you cover. We can’t promise a ranking, but your site will be set up properly from day one. If you want to show up for more searches later, have a look at [SEO](/seo).' },
  { q: 'Is hosting included?', a: 'Yes. Hosting is free for as long as your site is with us. We set it up as part of the build, so your site goes live the day it’s finished.' },
  { q: 'Do we need to meet?', a: 'No. We can do everything over WhatsApp, email or a video call, and you’ll see the site before it goes live.' },
];

export const seoFaqs: Faq[] = [
  { q: 'How long does SEO take?', a: 'Usually a few months. Google can find a new page within days, but moving up for searches other businesses want takes steady work. Your monthly report shows what’s been done in the meantime.' },
  { q: 'How much does SEO cost?', a: 'It depends on how many services and areas you want to cover. You’ll get a monthly price before we start. South African businesses can see rand pricing on the city pages: ' + zaSeo + '.' },
  { q: 'Can you guarantee we’ll rank first?', a: 'No. Google decides rankings, so anyone promising a specific position is guessing. What we can promise is the work itself: new pages, fixes and a report every month.' },
  { q: 'Should we do SEO or Google Ads?', a: 'Ads put you at the top straight away, but they stop as soon as you stop paying. SEO takes longer, and the pages keep working for you afterwards. Some businesses run ads while their SEO builds up.' },
  { q: 'Can you work on our existing website?', a: 'Usually, yes. We’ll take a look first and tell you what we’d fix. If the site itself is holding you back, we’ll tell you that too, since sometimes a rebuild costs less than patching an old site.' },
];

const base = { updated: TODAY, ogSub: OG_SUB };

export const CORE: Record<string, PageMeta> = {
  home: { ...base, path: '/', title: 'Websites and SEO for Small Businesses | Renovo Studio',
    description: 'Websites and SEO for small businesses in South Africa and the US. Most sites are live in 1–3 days, with a fixed price agreed before any work starts.',
    h1: 'A new website by the end of the week', ogTitle: 'A new website by the end of the week', faqs: homeFaqs,
    keyword: 'websites and seo for small businesses', priority: '1.0', service: { name: 'Website design', type: 'Website design' } },
  websites: { ...base, path: '/websites', title: 'Small Business Websites · Live in 1–3 Days | Renovo Studio',
    description: 'Small business websites that tell people what you do and make it easy to call you. Words written for you, a fixed price upfront, live in 1–3 days.',
    h1: 'Small business websites, live in 1–3 days', faqs: webFaqs, nav: '/websites', keyword: 'small business websites', priority: '0.9',
    service: { name: 'Small business website design', type: 'Website design' } },
  seo: { ...base, path: '/seo', title: 'SEO for Small Businesses · Monthly SEO | Renovo Studio',
    description: 'SEO for small businesses: new pages for your services and areas, fixes to your site, your Google Business Profile and a clear report every month.',
    h1: 'SEO for small businesses', faqs: seoFaqs, nav: '/seo', keyword: 'seo for small businesses', priority: '0.9',
    service: { name: 'SEO for small businesses', type: 'Search engine optimisation' } },
  work: { ...base, path: '/work', title: 'Website Design Portfolio | Renovo Studio',
    description: 'Website design portfolio from Renovo Studio: sites for builders, roofers, a dental practice, an artwork installer and more, in South Africa and the US.',
    h1: 'Websites we’ve built', nav: '/work', keyword: 'website design portfolio', priority: '0.8' },
  about: { ...base, path: '/about', title: 'About Renovo Studio · Web Design and SEO, Cape Town',
    description: 'Renovo Studio is a web design and SEO agency in Cape Town, founded by Matthew Rissik, building websites for small businesses in South Africa and abroad.',
    h1: 'About Renovo Studio', nav: '/about', keyword: 'matthew rissik', priority: '0.6', pageType: 'AboutPage' },
  contact: { ...base, path: '/contact', title: 'Get Your Website Started | Renovo Studio',
    description: 'Get your website started with Renovo Studio. Tell us what you do and where you work, and we’ll get back to you with a quote and a date.',
    h1: 'Get your website started', priority: '0.7', pageType: 'ContactPage' },
  privacy: { ...base, path: '/privacy', title: 'Privacy | Renovo Studio',
    description: 'How Renovo Studio handles your information: no cookies or analytics on this website, and enquiries used only to reply and quote, in line with POPIA.',
    h1: 'Privacy', priority: '0.6', noindex: true },
  blog: { ...base, path: '/blog', title: 'Blog: Websites and SEO for Small Businesses | Renovo Studio',
    description: 'The Renovo Studio blog for small business owners: website costs, domains, hosting and getting found on Google, written by Matthew Rissik of Renovo Studio.',
    h1: 'The Renovo Studio blog', nav: '/blog', priority: '0.6', pageType: 'CollectionPage' },
  notFound: { ...base, path: '/404', title: 'Page Not Found | Renovo Studio',
    description: 'This page isn’t here. It may have moved when the site was rebuilt. Find Renovo Studio’s websites, SEO, work and contact pages instead, all linked below.',
    h1: 'That page isn’t here', priority: '0.6', noindex: true },
};
