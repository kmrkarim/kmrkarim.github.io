{
  const P = window.PUBS || [];
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const TOPICS = {ghg: 'Greenhouse gas fluxes', remote: 'Remote sensing and landscapes', eco: 'Forest and mangrove ecology', soil: 'Soil and biochar'};
  const list = document.getElementById('list'), q = document.getElementById('q');
  const yearsEl = document.getElementById('years'), topicsEl = document.getElementById('topics');
  const years = [...new Set(P.map(p => p.y))].sort((a, b) => b - a);
  let year = 'all', topic = 'all';

  yearsEl.innerHTML = ['all', ...years].map(y => `<button type="button" data-y="${y}" aria-pressed="${y === 'all'}">${y === 'all' ? 'All years' : y}</button>`).join('');
  topicsEl.innerHTML = ['all', ...Object.keys(TOPICS)].map(k => `<button type="button" class="tag${k === 'all' ? ' on' : ''}" data-k="${k}" style="cursor:pointer;min-height:36px;font:inherit;font-size:13.5px;margin:0 6px 8px 0">${k === 'all' ? 'All topics' : TOPICS[k]}</button>`).join('');

  const hl = a => esc(a).replace(/(Karim, M\. ?R\.)/g, '<b class="me">$1</b>');
  function render() {
    const term = q.value.trim().toLowerCase();
    const hits = P.filter(p => (year === 'all' || p.y == year) && (topic === 'all' || p.k === topic) &&
      (!term || (p.t + ' ' + p.a + ' ' + p.j).toLowerCase().includes(term)));
    if (!hits.length) { list.innerHTML = '<p class="empty">No publications match. Try another word or clear the filters.</p>'; return; }
    const byY = {};
    hits.forEach(p => (byY[p.y] = byY[p.y] || []).push(p));
    list.innerHTML = Object.keys(byY).sort((a, b) => b - a).map(y =>
      `<div class="yr">${y} <small>${byY[y].length} ${byY[y].length === 1 ? 'paper' : 'papers'}</small></div>` +
      byY[y].map(p => `<div class="pub"><div><div class="t">${esc(p.t)}</div><div class="a">${hl(p.a)}</div>
        <div class="j">${esc(p.j)}${p.v ? ', ' + esc(p.v) : ''}${p.chapter ? ' <span class="tag">Book chapter</span>' : ''}</div></div>
        <div class="links"><a href="https://doi.org/${esc(p.doi)}" rel="noopener">DOI</a><button type="button" class="cite" data-doi="${esc(p.doi)}" style="font:inherit;font-size:14px;padding:6px 12px;border:1px solid var(--line);border-radius:6px;background:none;color:var(--link);cursor:pointer;min-height:36px">Copy citation</button></div></div>`).join('')
    ).join('');
  }
  yearsEl.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; year = b.dataset.y;
    yearsEl.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', String(x === b))); render(); });
  topicsEl.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; topic = b.dataset.k;
    topicsEl.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b)); render(); });
  q.addEventListener('input', render);
  list.addEventListener('click', async e => {
    const b = e.target.closest('.cite'); if (!b) return;
    const p = P.find(x => x.doi === b.dataset.doi);
    const txt = `${p.a} (${p.y}). ${p.t}. ${p.j}${p.v ? ', ' + p.v : ''}. https://doi.org/${p.doi}`;
    try { await navigator.clipboard.writeText(txt); b.textContent = 'Copied'; } catch (_) { b.textContent = 'Copy failed'; }
    setTimeout(() => b.textContent = 'Copy citation', 1600);
  });
  render();
}
