// The small part of Markdown that a sources page uses: headings, paragraphs, lists, tables, bold, italics,
// <links> and two spaces at a line's end for a line break.
const escapeHtml = text => text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#039;');
function inlineHtml(text) {
  return escapeHtml(text)
    .replace(/&lt;(https:\/\/[^\s]+?)&gt;/g, (_, url) => `<a href="${url}">${new URL(url.replace(/&amp;/g, '&')).hostname.replace(/^www\./, '')}</a>`)
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>');
}
export function sourcesHtml(markdown) {
  const cells = row => row.trim().replace(/^\||\|$/g, '').split('|').map(c => c.trim());
  return markdown.trim().split(/\n{2,}/).map(block => {
    const lines = block.split('\n');
    const heading = block.match(/^(#{2,3}) (.+)$/);
    if (heading) {
      const id = heading[2].toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
      return `<h${heading[1].length} id="${id}">${inlineHtml(heading[2])}</h${heading[1].length}>`;
    }
    if (lines.every(l => l.startsWith('- '))) return `<ul>\n${lines.map(l => `  <li>${inlineHtml(l.slice(2))}</li>`).join('\n')}\n</ul>`;
    if (lines[0].startsWith('|')) {
      const head = cells(lines[0]);
      const rows = lines.slice(2).map(l => `  <tr>${cells(l).map((c, i) => `<td data-label="${escapeHtml(head[i])}">${inlineHtml(c)}</td>`).join('')}</tr>`);
      return `<table class="sources-table">\n  <thead><tr>${head.map(h => `<th scope="col">${inlineHtml(h)}</th>`).join('')}</tr></thead>\n  <tbody>\n${rows.join('\n')}\n  </tbody>\n</table>`;
    }
    return `<p>${lines.map(l => inlineHtml(l.trimEnd())).join(/ {2}\n/.test(block) ? '<br>\n' : '\n')}</p>`;
  }).join('\n');
}
