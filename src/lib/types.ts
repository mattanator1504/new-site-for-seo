export interface Faq { q: string; a: string }

export interface PageMeta {
  path: string;
  title: string;
  description: string;
  h1: string;
  ogTitle?: string;
  /** One primary keyword per page, never reused (checked at build). */
  keyword?: string;
  priority: string;
  updated: string;
  noindex?: boolean;
  pageType?: string;
  faqs?: Faq[];
  /** The nav item marked as current. */
  nav?: string;
  service?: { name: string; type: string; areas?: string[]; areaType?: string };
  /** "za" pages may carry rand prices and price schema. Core pages have none. */
  market?: 'za' | 'intl';
  post?: { published: string; updated: string };
  summary?: string;
  /** A case study: the project slug in PROJECTS, for its Article schema. */
  study?: { slug: string; published: string };
  /** Items a collection page lists (blog posts), for its ItemList schema. */
  list?: { name: string; url: string; description?: string; date?: string }[];
  ogSub: string;
}
