import { SITE_URL, WHATSAPP } from '../data/offer';

export const TODAY = new Date().toISOString().slice(0, 10);

export const NAV: [string, string][] = [
  ['/websites', 'Websites'], ['/seo', 'SEO'], ['/work', 'Work'], ['/about', 'About'], ['/blog', 'Blog'],
];

export function urlFor(path: string): string {
  return SITE_URL + (path === '/' ? '' : path);
}

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
export function fmtDate(d: string): string {
  const [y, m, dd] = d.split('-');
  return `${Number(dd)} ${MONTHS[Number(m) - 1]} ${y}`;
}

export function waLink(text = "Hi Renovo Studio, I'd like to get a website started."): string | null {
  return WHATSAPP ? `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text)}` : null;
}

export function domainOf(url: string | undefined, fallback: string): string {
  return (url ?? '').replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '') || fallback;
}

export function slugify(s: string): string {
  return s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
}
