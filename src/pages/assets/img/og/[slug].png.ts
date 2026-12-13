/** Social preview images (1200×630), one per page, drawn at build time in the site's own type and colours. */
import { readFileSync } from 'node:fs';
import { Resvg } from '@resvg/resvg-js';
import type { APIRoute } from 'astro';
import satori from 'satori';
import { allPages, ogPath } from '../../../../lib/pages';
import type { PageMeta } from '../../../../lib/types';

const font = (w: number) => readFileSync(`node_modules/@fontsource/onest/files/onest-latin-${w}-normal.woff`);
const logo = 'data:image/png;base64,' + readFileSync('public/assets/img/renovo-logo.png').toString('base64');
const fonts = [
  { name: 'Onest', data: font(400), weight: 400 as const, style: 'normal' as const },
  { name: 'Onest', data: font(500), weight: 500 as const, style: 'normal' as const },
];

export async function getStaticPaths() {
  return (await allPages()).map((page) => ({ params: { slug: ogPath(page).split('/').pop()!.replace(/\.png$/, '') }, props: { page } }));
}

const h = (type: string, style: Record<string, unknown>, children?: unknown) => ({ type, props: { style, children } });

export const GET: APIRoute = async ({ props }) => {
  const page = props.page as PageMeta;
  const title = page.ogTitle ?? page.h1;
  // satori adds padding to width and height, so the box is the canvas minus the padding
  const tree = h('div', { width: 1200 - 160, height: 630 - 144, display: 'flex', flexDirection: 'column', justifyContent: 'space-between', padding: '72px 80px', background: '#eceeea', fontFamily: 'Onest', color: '#121411' }, [
    { type: 'img', props: { src: logo, width: 230, height: 70 } },
    h('div', { fontSize: title.length > 48 ? 68 : 80, fontWeight: 500, lineHeight: 1.02, letterSpacing: '-0.045em', maxWidth: 1000 }, title),
    h('div', { display: 'flex', alignItems: 'center', gap: 20, fontSize: 30, color: '#4c4f48', borderTop: '1px solid rgba(18,20,17,.18)', paddingTop: 28 }, [
      h('div', { width: 48, height: 6, background: '#1d5c3f' }),
      h('div', {}, page.ogSub),
    ]),
  ]);
  const svg = await satori(tree as never, { width: 1200, height: 630, fonts });
  const png = new Resvg(svg, { fitTo: { mode: 'width', value: 1200 } }).render().asPng();
  return new Response(new Uint8Array(png), { headers: { 'Content-Type': 'image/png' } });
};
