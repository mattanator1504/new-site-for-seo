/**
 * The tiny markup used in content strings (landing pages, FAQs, answers):
 * paragraphs, ## h2, ### h3, - lists, 1. lists, | tables |, **bold** and [links](url).
 * External links open in a new tab. Output is HTML for set:html.
 */
import { SITE_URL } from '../data/offer';

export function esc(s: string): string {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#x27;');
}

function unesc(s: string): string {
  return s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&gt;/g, '>').replace(/&lt;/g, '<').replace(/&amp;/g, '&');
}

export function inline(s: string): string {
  let t = esc(s).replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  t = t.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_m, text: string, rawUrl: string) => {
    const url = unesc(rawUrl);
    const ext = url.startsWith('http') && !url.startsWith(SITE_URL);
    return `<a href="${esc(url)}"${ext ? ' target="_blank" rel="noopener"' : ''}>${text}</a>`;
  });
  return t;
}

export function md(text: string): string {
  const out: string[] = [];
  for (const block of text.trim().split(/\n\s*\n/)) {
    const lines = block.trim().split('\n').map((l) => l.trimEnd());
    if (!lines.length || !lines[0]) continue;
    const first = lines[0];
    if (first.startsWith('## ')) {
      out.push(`<h2>${inline(first.slice(3))}</h2>`);
      if (lines.length > 1) out.push(md(lines.slice(1).join('\n')));
    } else if (first.startsWith('### ')) {
      out.push(`<h3>${inline(first.slice(4))}</h3>`);
      if (lines.length > 1) out.push(md(lines.slice(1).join('\n')));
    } else if (lines.every((l) => l.startsWith('- '))) {
      out.push('<ul>' + lines.map((l) => `<li>${inline(l.slice(2))}</li>`).join('') + '</ul>');
    } else if (lines.every((l) => /^\d+\. /.test(l))) {
      out.push('<ol>' + lines.map((l) => `<li>${inline(l.split('. ').slice(1).join('. '))}</li>`).join('') + '</ol>');
    } else if (first.startsWith('|')) {
      const rows = lines
        .filter((l) => !/^\|[\s:|-]+\|$/.test(l))
        .map((l) => l.replace(/^\|+|\|+$/g, '').split('|').map((c) => c.trim()));
      const [head, ...body] = rows;
      let t = '<div class="table-wrap"><table><thead><tr>' + head.map((c) => `<th scope="col">${inline(c)}</th>`).join('') + '</tr></thead><tbody>';
      for (const r of body) {
        t += '<tr>' + r.map((c, i) => (i === 0 ? `<th scope="row">${inline(c)}</th>` : `<td>${inline(c)}</td>`)).join('') + '</tr>';
      }
      out.push(t + '</tbody></table></div>');
    } else {
      out.push('<p>' + inline(lines.join(' ')) + '</p>');
    }
  }
  return out.join('\n');
}

/** Markup to plain text, for schema. */
export function plain(text: string): string {
  let t = text.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');
  t = t.replace(/\*\*/g, '').replace(/^#{2,3} /gm, '');
  t = t.replace(/^\s*(- |\d+\. )/gm, '');
  t = t.replace(/^\|[\s:|-]+\|$/gm, '').replace(/\|/g, ' ');
  return t.replace(/\s+/g, ' ').trim();
}
