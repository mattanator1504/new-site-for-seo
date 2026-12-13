// @ts-check
import { defineConfig } from 'astro/config';
import rehypeRenovo from './src/lib/rehype-renovo.mjs';
import { blockers } from './src/data/offer.ts';

export default defineConfig({
  site: 'https://renovostudio.co',
  trailingSlash: 'never',
  // /about is about.html, served by Vercel's cleanUrls, as before.
  build: { format: 'file', inlineStylesheets: 'always' },
  devToolbar: { enabled: false },
  markdown: { smartypants: false, rehypePlugins: [rehypeRenovo] },
  integrations: [{
    name: 'renovo-blockers',
    hooks: {
      'astro:build:done': ({ logger }) => {
        const b = blockers();
        if (b.length) logger.warn('GO-LIVE BLOCKERS (facts still to confirm, written around for now):\n' + b.map((x) => '  - ' + x).join('\n'));
      },
    },
  }],
});
