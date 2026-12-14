/**
 * Meta and FAQs for the core pages: home, websites, SEO, work, about, contact, privacy, blog, 404.
 * These are read by businesses anywhere, so they carry no prices. The page bodies are in src/pages/.
 */
import { OG_SUB } from './offer';
import { TODAY } from '../lib/site';
import type { Faq, PageMeta } from '../lib/types';


export const homeFaqs: Faq[] = [
  { q: 'How much does a website cost?', a: 'It depends on how many pages you need, and you get a fixed price before any work starts.' },
  { q: 'How long does it take?', a: 'Most sites are ready in 1–3 days once we know what you do, where you work and how customers should get hold of you. Photos and a logo help, but you can send those later.' },
  { q: 'Will our site show up on Google?', a: 'We build every site so Google can understand it, with a page for each service and the areas you work in. We can’t promise a ranking, and nobody honest can. If you want to show up for more searches over time, that’s what [SEO](/seo) is for.' },
  { q: 'Is hosting included?', a: 'Yes. Hosting is free for as long as your site is with us. We set it up as part of the build, so your site goes live the day it’s finished.' },
  { q: 'Do you work with businesses in other countries?', a: 'Yes. Our clients so far are in the US and South Africa. Everything happens over WhatsApp, email or video calls, so which city or country you’re in makes no difference to the work.' },
];

export const webFaqs: Faq[] = [
  { q: 'How much does a website cost?', a: 'It depends on how many pages you need. Tell us what you offer and where, and we’ll come back with a fixed price before any work starts.' },
  { q: 'How can it be done in 1–3 days?', a: 'Websites usually take weeks because the owner has to write the text and find photos first. We write the words, and photos can come later, so once we know what you do and where, we can start building.' },
  { q: 'What do we need to send you?', a: 'Just the basics: what you do, where you work, how customers should contact you, and any photos or a logo you have. We’ll write the text. No photos yet? That’s fine, we can work around it.' },
  { q: 'Will our site show up on Google?', a: 'We build every site so Google can understand it, with a page for each service and the areas you cover. We can’t promise a ranking. If you want to show up for more searches later, have a look at [SEO](/seo).' },
  { q: 'Is hosting included?', a: 'Yes. Hosting is free for as long as your site is with us. We set it up as part of the build, so your site goes live the day it’s finished.' },
  { q: 'Do we need to meet?', a: 'No. We can do everything over WhatsApp, email or a video call, and you’ll see the site before it goes live.' },
];

export const seoFaqs: Faq[] = [
  { q: 'How long does SEO take?', a: 'Usually a few months. Google can find a new page within days, but moving up for searches other businesses want takes steady work. Your monthly report shows what’s been done in the meantime. There’s no minimum term. We recommend at least 3 months before you judge the results.' },
  { q: 'How much does SEO cost?', a: 'It depends on how many services and areas you want to cover. You’ll get a monthly price before we start.' },
  { q: 'Can you guarantee we’ll rank first?', a: 'No. Google decides rankings, so anyone promising a specific position is guessing. We promise the work: new pages, fixes and a report every month.' },
  { q: 'Should we do SEO or Google Ads?', a: 'Ads put you at the top straight away, but they stop as soon as you stop paying. SEO takes longer, and the pages keep working for you afterwards. Some businesses run ads while their SEO builds up.' },
  { q: 'Can you work on our existing website?', a: 'Usually, yes. We’ll take a look first and tell you what we’d fix. If the site itself is holding you back, we’ll tell you that too, since sometimes a rebuild costs less than patching an old site.' },
];

const base = { updated: TODAY, ogSub: OG_SUB };

export const CORE: Record<string, PageMeta> = {
  home: { ...base, path: '/', title: 'Web Design and SEO Agency for B2B and B2C | Renovo Studio',
    description: 'A web design and SEO agency for businesses that sell to customers or to other companies. Most sites go live in 1–3 days, at a fixed price agreed upfront.',
    h1: 'A new website by the end of the week', ogTitle: 'A new website by the end of the week', faqs: homeFaqs,
    keyword: 'web design and seo agency', priority: '1.0', service: { name: 'Website design', type: 'Website design' } },
  websites: { ...base, path: '/websites', title: 'Business Website Design · Live in 1–3 Days | Renovo Studio',
    description: 'Business website design for B2B and B2C companies. We write the words, agree a fixed price upfront and most sites go live in 1–3 days.',
    h1: 'Business website design, live in 1–3 days', faqs: webFaqs, nav: '/websites', keyword: 'business website design', priority: '0.9',
    service: { name: 'Business website design', type: 'Website design' } },
  seo: { ...base, path: '/seo', title: 'SEO Services for B2B and B2C Businesses | Renovo Studio',
    description: 'SEO services for B2B and B2C businesses: new pages for your services and areas, fixes to your site, your Google Business Profile and a clear report every month.',
    h1: 'SEO services for B2B and B2C businesses', faqs: seoFaqs, nav: '/seo', keyword: 'seo services', priority: '0.9',
    service: { name: 'SEO services', type: 'Search engine optimisation' } },
  work: { ...base, pageType: 'CollectionPage', path: '/work', title: 'Website Design Portfolio | Renovo Studio',
    description: 'Website design portfolio from Renovo Studio: sites for builders, roofers, a dental practice, an artwork installer and more, in South Africa and the US.',
    h1: 'Websites we’ve built', nav: '/work', keyword: 'website design portfolio', priority: '0.8' },
  about: { ...base, path: '/about', title: 'About Renovo Studio · Web Design and SEO, Cape Town',
    description: 'Renovo Studio is a web design and SEO agency in Cape Town, founded by Matthew Rissik, building websites and doing SEO for B2B and B2C businesses.',
    h1: 'About Renovo Studio', nav: '/about', keyword: 'matthew rissik', priority: '0.6', pageType: 'AboutPage' },
  locations: { ...base, pageType: 'CollectionPage', path: '/locations', title: 'Locations: Where We Build Websites and Do SEO | Renovo Studio',
    description: 'We work with businesses anywhere. These are the places with their own Renovo Studio page, with local examples and local prices where we have them.',
    h1: 'Locations', priority: '0.5' },
  contact: { ...base, path: '/contact', title: 'Get Your Website Started | Renovo Studio',
    description: 'Get your website started with Renovo Studio. Tell us what you do and where you work, and we’ll get back to you with a quote and a date.',
    h1: 'Get your website started', priority: '0.7', pageType: 'ContactPage' },
  privacy: { ...base, path: '/privacy', title: 'Privacy | Renovo Studio',
    description: 'How Renovo Studio handles your information: no cookies or analytics on this website, and enquiries used only to reply and quote, in line with POPIA.',
    h1: 'Privacy', priority: '0.6', noindex: true },
  blog: { ...base, path: '/blog', title: 'Blog: Websites and SEO for Businesses | Renovo Studio',
    description: 'The Renovo Studio blog for business owners and marketers: website costs, domains, hosting and getting found on Google, written by Matthew Rissik of Renovo Studio.',
    h1: 'The Renovo Studio blog', nav: '/blog', priority: '0.6', pageType: 'CollectionPage' },
  notFound: { ...base, path: '/404', title: 'Page Not Found | Renovo Studio',
    description: 'This page isn’t here. It may have moved when the site was rebuilt. Find Renovo Studio’s websites, SEO, work and contact pages instead, all linked below.',
    h1: 'That page isn’t here', priority: '0.6', noindex: true },
};
