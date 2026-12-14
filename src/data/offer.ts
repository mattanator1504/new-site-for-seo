/**
 * Every fact the site states lives here. Source: RENOVO-BRIEF.md (13 Dec 2026).
 *
 * Rule: never invent a fact. Anything Matthew hasn't confirmed stays null, shows up in
 * blockers() (printed by the build), and the copy is written around it.
 */

export const SITE_URL = 'https://renovostudio.co';
export const EMAIL = 'matt@renovostudio.co'; // ⚠ mailbox being set up by Matthew
export const WHATSAPP: string | null = null; // ⚠ digits only, e.g. "27821234567". When set, every CTA becomes one tap to WhatsApp.
export const SEO_PRICE_ZAR: number | null = 600; // SEO from R600 a month (Matthew, 13 Dec 2026)
/** No minimum term. We recommend at least 3 months before judging results (owner, 13 Dec 2026). */
export const SEO_MIN_TERM: string | null = 'No minimum term. We recommend at least 3 months, which is usually how long before you start to see improvements.';
export const HOSTING = 'Free while your site is with us'; // hosting is free for as long as the client stays with Renovo
export const PRICE_INCLUDES: string | null = null; // ⚠ domain? edits after launch? who owns it? Unanswered: no copy about those.
export const US_CHARTS_OK = false; // ⚠ Extreme Makeover / JB Custom Design / Wayland numbers stay off until confirmed.

export const CTA = 'Get your website started';

export const ORG_DESCRIPTION =
  'A web design and SEO agency in Cape Town, founded by Matthew Rissik, for small businesses in ' +
  'South Africa and abroad. Websites built in 1–3 days at a fixed price agreed before any work starts.';
export const OG_SUB = 'Renovo Studio · websites and SEO, from Cape Town';
export const OG_SUB_ZA = 'Renovo Studio · websites from R999, live in 1–3 days'; // SA landing pages
export const OG_SUB_BLOG = 'Renovo Studio blog · by Matthew Rissik';
export const ORG_SAME_AS: string[] = []; // add Google Business Profile, Clutch, GoodFirms etc. as they go live
export const PERSON_SAME_AS = [
  'https://matthewrissik.com',
  'https://www.linkedin.com/in/matthew-rissik/',
  'https://x.com/matthewrissik',
  'https://www.youtube.com/@MatthewRissik',
  'https://www.instagram.com/matthewrissik',
];

export interface Package { name: string; price: string; amount: number | null; what: string; time: string; featured?: boolean }
export const PACKAGES: Package[] = [
  { name: '3–5 pages', price: 'R999', amount: 999, what: 'Home, about, services and contact. Enough for a business with one or two services.', time: 'Built in 1–3 days · free hosting' },
  { name: 'Up to 10 pages', price: 'R1,799', amount: 1799, what: 'Room for a page per service, so each one can show up for its own search.', time: 'Built in 1–3 days · free hosting', featured: true },
  { name: 'Bigger than 10 pages', price: 'Custom quote', amount: null, what: 'Tell us what you need. You get a fixed price before anything starts.', time: 'Timeline agreed with the quote' },
];
export const TERMS = 'Fixed price, agreed before any work starts. Hosting is free for as long as your site is with us. The same prices wherever you are in South Africa.';

export type Step = [title: string, text: string];
export const STEPS: Step[] = [
  ['We talk, and you get a price', 'Tell us by WhatsApp, email or a call what you do, where you work and what you want people to do on the site. You get a fixed price and a date before anything starts.'],
  ['We design it and write every word', 'Send photos and your logo if you have them. We build the pages and write the words, with a way to call or message you on every page.'],
  ['You check it, and it goes live', 'You look it over on your phone and tell us what to change. Once you’re happy, it goes live on free hosting.'],
];
export const STEP_TILES: [string, string][] = [['Day', '1'], ['Day', '2'], ['Day', '3']];
export const STEP_AFTER = 'Once the site is live, our [SEO](/seo) work adds pages and fixes each month so it shows up for more searches.';

export const SEO_STEPS: Step[] = [
  ['We look at where you stand', 'Which searches you show up for now, what’s holding the site back and which pages are missing. Then a plan and a monthly price, agreed before anything starts.'],
  ['Fixes first', 'Slow pages, missing titles and anything that stops Google reading the site properly.'],
  ['New pages and profile updates', 'A page for each service and area you want to be found for, and regular updates to your Google Business Profile.'],
  ['A short report', 'What we did that month, which pages went live and what Google Search Console is showing.'],
];
export const SEO_STEP_TILES: [string, string][] = [['Week', '1'], ['Month', '1'], ['Each', 'month'], ['Month', 'end']];

/** Hero facts. South African pages carry rand prices; core pages are read anywhere, so no prices. */
export const WEB_FACTS = ['From **R999**', 'Live in **1–3 days**', '**Free hosting** while you’re with us'];
export const SEO_FACTS = ['From **R600** a month', 'Exact price agreed **before** anything starts', 'A report every month'];
export const INTL_WEB_FACTS = ['Live in **1–3 days**', 'A fixed price **before** we start', '**Free hosting** while you’re with us'];
export const INTL_SEO_FACTS = ['Monthly price agreed **upfront**', 'New pages and fixes every month', 'A clear report each month'];

export const SILVER = {
  name: 'Silver Solutions Logistics',
  stats: [['Clicks from Google', '2.11K'], ['Times shown on Google', '60.4K'], ['Average position', '7.2']] as [string, string][],
  period: '16 months from December 2024',
  limit: 'Source: Google Search Console.',
};

export interface Project {
  slug: string; name: string; sector: string; note: string;
  url?: string; video?: boolean; preview?: boolean; kind?: string;
  /** Full-page screenshot at /assets/img/work/<slug>-page.webp: the tile scrolls it on hover. */
  page?: { w: number; h: number };
  /** Has a case study at /work/<slug> (src/content/work/<slug>.md). */
  study?: boolean;
}
/** Projects as listed on matthewrissik.com/projects. Silver Solutions is never linked (domain hijacked). */
export const PROJECTS: Project[] = [
  { slug: 'browns-picture-hanging', video: true, name: 'Browns Picture Hanging', sector: 'Artwork installation', preview: true, note: 'Website for a Cape Town picture hanging and artwork installation service.', url: 'https://www.brownspicturehanging.co.za/' },
  { slug: 'mahn-group', video: true, name: 'The M.A.H.N Group', sector: 'Construction', preview: true, note: 'Website for a San Antonio builder of custom homes, rentals and commercial projects.', url: 'https://www.mahnconstruction.com/' },
  { slug: 'jb-custom-design', video: true, name: 'JB Custom Design', sector: 'Cabinetry and interiors', preview: true, note: 'Website for a Las Vegas custom cabinetry and interior design studio.', url: 'https://www.jbcustomdesign.com/' },
  { slug: 'extreme-makeover', video: true, name: 'Extreme Makeover', sector: 'Home repair', preview: true, note: 'Website for a Pelham, NH contractor doing remodels, repairs and decks.', url: 'https://www.extrememakeovercustomhomerepair.com/' },
  { slug: 'cape-town-dentist', page: { w: 332, h: 2000 }, name: 'Cape Town Dentist', sector: 'Dental', note: 'Website for an emergency dental practice in Cape Town.' },
  { slug: 'silver-solutions', study: true, page: { w: 720, h: 3236 }, name: 'Silver Solutions Logistics', sector: 'Logistics', note: 'A logistics website redesign that leads with the company’s main services, with a simple quote request.' },
  { slug: 'cj-stafford-construction', study: true, video: true, name: 'CJ Stafford Construction', sector: 'Construction', note: 'Website for a Glendale, California builder doing homes, commercial buildings and remodels.', url: 'https://cjstaffordconstruction.com/' },
  { slug: 'karpel-associates', video: true, name: 'Karpel Associates', sector: 'Executive search', note: 'Website for an executive search firm that recruits for renewable energy.', url: 'https://karpelassociates.com/' },
  { slug: 'a-better-quality-roofing', video: true, name: 'A Better Quality Roofing', sector: 'Roofing', note: 'Website for a roofing company serving the St. Louis metro area and Illinois.', url: 'https://www.abetterqualityroofingllc.com/' },
  { slug: 'wayland-kitchens', video: true, name: 'Wayland Kitchens & Baths', sector: 'Kitchens and baths', note: 'Website for a kitchen and bath remodelling company in Needham, Massachusetts.', url: 'https://waylandkitchens.com/' },
  { slug: 'lloyds-global-logistics', page: { w: 304, h: 2000 }, name: 'Lloyd’s Global Logistics', sector: 'Logistics', kind: 'Website and SEO', note: 'Website and SEO for a logistics company.' },
  { slug: 'mike-k-realtor', study: true, video: true, name: 'Mike K Realtor', sector: 'Real estate', note: 'A brand website for a new real estate agent.', url: 'https://mikekrealtor.com/' },
  { slug: 'fractional-ceo', video: true, name: 'Fractional CEO', sector: 'Consulting', kind: 'Website and SEO', note: 'A launch website and SEO plan for a new fractional executive firm.', url: 'https://www.fractional-ceo.com/' },
];

/** The four live sites shown big on the home, websites and work pages (2×2). */
export const FEATURED = ['browns-picture-hanging', 'mahn-group', 'jb-custom-design', 'wayland-kitchens'];

/** The South African landing pages, linked from the footer and the websites and SEO pages
 * by place name only (the keywords stay on the landing pages themselves). */
export const FOOTER_WEB: [string, string][] = [
  ['website-design-cape-town', 'Cape Town'],
  ['web-design-pretoria', 'Pretoria'],
  ['web-design-sandton', 'Sandton'],
  ['website-design-durban', 'Durban'],
];
export const FOOTER_SEO: [string, string][] = [
  ['seo-cape-town', 'Cape Town'],
  ['seo-johannesburg', 'Johannesburg'],
  ['seo-durban', 'Durban'],
  ['seo-south-africa', 'South Africa'],
];

export function blockers(): string[] {
  const out: string[] = [];
  if (!WHATSAPP) out.push("WhatsApp number (src/data/offer.ts WHATSAPP). CTAs point to /contact and email until it's set.");
  out.push('Email matt@renovostudio.co must be receiving mail before launch.');
  if (!PRICE_INCLUDES) out.push('What the website price includes besides hosting (domain, edits after launch, ownership). No copy about those yet.');
  if (!SEO_PRICE_ZAR) out.push('SEO monthly price. SEO pages say the price comes before anything starts.');
  if (!SEO_MIN_TERM) out.push('SEO minimum term. Not mentioned on SEO pages yet.');
  if (!US_CHARTS_OK) out.push('US Search Console charts (Extreme Makeover, JB Custom Design, Wayland). Not shown.');
  out.push('Matthew adds 301s on matthewrissik.com only after each page here is live.');
  return out;
}
