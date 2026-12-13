/**
 * Markdown output in the site's own shape: tables scroll inside a .table-wrap with header
 * scopes and a row header, and links to other sites open in a new tab.
 */
const SITE = 'https://renovostudio.co';

function walk(node, fn, parent) {
  fn(node, parent);
  for (const c of node.children ?? []) walk(c, fn, node);
}

export default function rehypeRenovo() {
  return (tree) => {
    walk(tree, (node, parent) => {
      if (node.type !== 'element') return;
      if (node.tagName === 'a') {
        const href = String(node.properties?.href ?? '');
        if (href.startsWith('http') && !href.startsWith(SITE)) {
          node.properties.target = '_blank';
          node.properties.rel = ['noopener'];
        }
      }
      if (node.tagName === 'table' && parent && !(parent.properties?.className ?? []).includes('table-wrap')) {
        const i = parent.children.indexOf(node);
        parent.children[i] = { type: 'element', tagName: 'div', properties: { className: ['table-wrap'] }, children: [node] };
        walk(node, (n, p) => {
          if (n.type !== 'element') return;
          if (n.tagName === 'th') n.properties.scope = 'col';
          if (n.tagName === 'tr' && p?.tagName === 'tbody') {
            const first = n.children.find((c) => c.type === 'element');
            if (first && first.tagName === 'td') { first.tagName = 'th'; first.properties.scope = 'row'; }
          }
        });
      }
    });
  };
}
