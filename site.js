{
  /* Content comes from data/*.json (edit with Pages CMS). All values are inserted as text. */
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const $ = id => document.getElementById(id);
  const page = document.body.dataset.page;
  const get = n => fetch(`data/${n}.json?t=${Date.now()}`).then(r => r.json()).catch(() => null);
  const img = p => esc(String(p || '').replace(/^\//, ''));
  const paras = t => String(t || '').split(/\n\s*\n/).map(p => `<p>${esc(p.trim())}</p>`).join('');
  const COLORS = ['#e4572e', '#3f88c5', '#5fae7c', '#12372a', '#b07d2b', '#7a5ea8'];
  const TOPICS = ['Greenhouse gas fluxes', 'Remote sensing and landscapes', 'Forest and mangrove ecology', 'Soil and biochar'];
  const SUB = {research: 'Greenhouse gas exchange between vegetation, soils and the atmosphere, from leaf to landscape.',
    teaching: 'Teaching at the University of Toronto, and research awards and fellowships.',
    news: 'Media coverage and announcements.', gallery: 'Fieldwork, experiments and events.',
    contact: 'For collaboration, data requests or student inquiries.'};
  const subEl = document.querySelector('.pagehead p[id]');
  if (subEl && SUB[page]) subEl.textContent = SUB[page];

  // menu + year
  const btn = document.querySelector('.menu-btn'), nav = $('nav');
  if (btn && nav) btn.addEventListener('click', () => btn.setAttribute('aria-expanded', String(nav.classList.toggle('open'))));
  if ($('yr')) $('yr').textContent = new Date().getFullYear();

  const pubHTML = (p, full) => {
    const a = esc(p.authors).replace(/(Karim, M\. ?R\.)/g, '<b class="me">$1</b>');
    return `<div class="pub"><div><div class="t">${esc(p.title)}</div><div class="a">${a}${full ? '' : ` (${esc(p.year)})`}</div>
      <div class="j">${esc(p.journal)}${p.volume ? ', ' + esc(p.volume) : ''}${p.book_chapter ? ' <span class="tag">Book chapter</span>' : ''}</div></div>
      <div class="links">${p.doi ? `<a href="https://doi.org/${esc(p.doi)}" rel="noopener">DOI</a>` : ''}${full ? `<button type="button" class="cite" data-doi="${esc(p.doi)}">Copy citation</button>` : ''}</div></div>`;
  };
  const sortPubs = P => (P || []).slice().sort((a, b) => b.year - a.year);
  const themesHTML = T => (T || []).map((t, i) => `<div class="theme"><svg class="ic" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="20" fill="${COLORS[i % COLORS.length]}" opacity=".15"/><circle cx="22" cy="22" r="8" fill="${COLORS[i % COLORS.length]}"/></svg><h3>${esc(t.title)}</h3><p>${esc(t.description)}</p></div>`).join('');
  const newsHTML = N => (N || []).map(n => `<li>${n.url ? `<a href="${esc(n.url)}" rel="noopener"><strong>${esc(n.headline)}</strong></a>` : `<strong>${esc(n.headline)}</strong>`}<div class="meta">${esc([n.source, n.date].filter(Boolean).join(', '))}</div></li>`).join('');

  (async () => {
    const prof = await get('profile');
    if (prof) {
      document.querySelectorAll('[data-bind]').forEach(el => {
        const k = el.dataset.bind;
        if (k === 'avatar') { if (prof.avatar) el.src = img(prof.avatar); }
        else if (k === 'email-link') { el.textContent = prof.email || ''; el.href = 'mailto:' + (prof.email || ''); }
        else if (prof[k] != null) el.textContent = prof[k];
      });
      const links = prof.links || [];
      if ($('footer-links')) $('footer-links').innerHTML = links.map(l => `<li><a href="${esc(l.url)}" rel="noopener">${esc(l.name)}</a></li>`).join('');
      if ($('contact-links')) $('contact-links').innerHTML = links.map(l => `<li><a href="${esc(l.url)}" rel="noopener"><strong>${esc(l.name)}</strong></a></li>`).join('');
      if ($('hero-links')) $('hero-links').innerHTML = links.slice(0, 4).map(l => `<a href="${esc(l.url)}" rel="noopener">${esc(l.name)}</a>`).join('');
      if ($('about')) $('about').innerHTML = paras(prof.about);
      if ($('about-photo') && prof.about_photo) $('about-photo').src = img(prof.about_photo);
    }

    if (page === 'index') {
      const [P, T, F, N] = await Promise.all([get('publications'), get('themes'), get('field_photos'), get('news')]);
      const pubs = sortPubs(P);
      const first = pubs.filter(p => /^Karim/.test(p.authors)).length;
      const stats = [{value: pubs.length, label: 'peer-reviewed publications'}, {value: first, label: 'as first or sole author'}, ...((prof && prof.extra_stats) || [])];
      $('stats').innerHTML = stats.slice(0, 4).map(s => `<div><b>${esc(s.value)}</b><span>${esc(s.label)}</span></div>`).join('');
      $('themes').innerHTML = themesHTML(T);
      $('field').innerHTML = (F || []).map(f => `<figure><img src="${img(f.image)}" alt="${esc(f.caption)}" loading="lazy"><figcaption>${esc(f.caption)}</figcaption></figure>`).join('');
      $('recent').innerHTML = pubs.slice(0, 4).map(p => pubHTML(p, false)).join('');
      $('all-pubs').textContent = `All ${pubs.length} publications`;
      $('news').innerHTML = newsHTML((N || []).slice(0, 4));
    }

    if (page === 'research') {
      const [T, J] = await Promise.all([get('themes'), get('projects')]);
      $('themes').innerHTML = themesHTML(T);
      $('projects').innerHTML = (J || []).map(p => `<article class="proj"><div class="side"><span class="tag${p.status === 'Ongoing' ? ' on' : ''}">${esc(p.status)}</span>${p.partners ? `<div style="margin-top:10px">${esc(p.partners)}</div>` : ''}</div><div><h3>${esc(p.title)}</h3>${paras(p.description)}</div></article>`).join('');
    }

    if (page === 'teaching') {
      const [t, A] = await Promise.all([get('teaching'), get('awards')]);
      if (t) {
        $('t-role').textContent = t.role || 'Teaching';
        $('t-meta').textContent = [t.place, t.period].filter(Boolean).join(', ');
        $('courses').innerHTML = (t.courses || []).map(c => `<tr><td>${esc(c.course)}</td><td>${esc(c.code)}</td><td>${esc(c.level)}</td><td style="text-align:right">${esc(c.class_size)}</td></tr>`).join('');
        $('t-resp').textContent = t.responsibilities ? 'Responsibilities: ' + t.responsibilities : '';
      }
      $('awards').innerHTML = (A || []).map(a => `<li><h3 style="margin-bottom:4px">${esc(a.title)}</h3><div class="meta" style="margin-bottom:6px">${esc(a.years)}</div><p style="margin:0">${esc(a.description)}</p></li>`).join('');
    }

    if (page === 'news') $('news').innerHTML = newsHTML(await get('news'));

    if (page === 'gallery') {
      const G = await get('gallery') || [];
      const gal = $('gallery'), lb = $('lb'), big = lb.querySelector('img');
      gal.innerHTML = G.map((g, n) => `<button type="button" data-i="${n}" aria-label="Open photo: ${esc(g.caption)}"><img src="${img(g.image)}" alt="${esc(g.caption)}" loading="lazy"></button>`).join('');
      let cur = 0;
      const show = i => { cur = (i + G.length) % G.length; big.src = img(G[cur].image); big.alt = G[cur].caption || ''; };
      const close = () => { lb.classList.remove('open'); gal.querySelectorAll('button')[cur]?.focus(); };
      gal.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; show(+b.dataset.i); lb.classList.add('open'); lb.querySelector('.lb-close').focus(); });
      lb.querySelector('.lb-close').addEventListener('click', close);
      lb.querySelector('.lb-prev').addEventListener('click', () => show(cur - 1));
      lb.querySelector('.lb-next').addEventListener('click', () => show(cur + 1));
      lb.addEventListener('click', e => { if (e.target === lb) close(); });
      document.addEventListener('keydown', e => {
        if (!lb.classList.contains('open')) return;
        if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1);
      });
    }

    if (page === 'publications') {
      const P = sortPubs(await get('publications'));
      const years = [...new Set(P.map(p => p.year))].sort((a, b) => b - a);
      $('pub-sub').textContent = P.length ? `${P.length} journal articles and book chapters, ${years[years.length - 1]} to ${years[0]}.` : '';
      const topics = TOPICS.filter(t => P.some(p => p.topic === t)).concat([...new Set(P.map(p => p.topic).filter(t => t && !TOPICS.includes(t)))]);
      let year = 'all', topic = 'all';
      $('years').innerHTML = ['all', ...years].map(y => `<button type="button" data-y="${y}" aria-pressed="${y === 'all'}">${y === 'all' ? 'All years' : esc(y)}</button>`).join('');
      $('topics').innerHTML = ['all', ...topics].map(k => `<button type="button" class="tag${k === 'all' ? ' on' : ''}" data-k="${esc(k)}">${k === 'all' ? 'All topics' : esc(k)}</button>`).join('');
      const q = $('q'), list = $('list');
      const render = () => {
        const term = q.value.trim().toLowerCase();
        const hits = P.filter(p => (year === 'all' || String(p.year) === year) && (topic === 'all' || p.topic === topic) &&
          (!term || `${p.title} ${p.authors} ${p.journal}`.toLowerCase().includes(term)));
        if (!hits.length) { list.innerHTML = '<p class="empty">No publications match. Try another word or clear the filters.</p>'; return; }
        const byY = {}; hits.forEach(p => (byY[p.year] = byY[p.year] || []).push(p));
        list.innerHTML = Object.keys(byY).sort((a, b) => b - a).map(y =>
          `<div class="yr">${esc(y)} <small>${byY[y].length} ${byY[y].length === 1 ? 'paper' : 'papers'}</small></div>` + byY[y].map(p => pubHTML(p, true)).join('')).join('');
      };
      $('years').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; year = b.dataset.y;
        $('years').querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', String(x === b))); render(); });
      $('topics').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; topic = b.dataset.k;
        $('topics').querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b)); render(); });
      q.addEventListener('input', render);
      list.addEventListener('click', async e => {
        const b = e.target.closest('.cite'); if (!b) return;
        const p = P.find(x => x.doi === b.dataset.doi); if (!p) return;
        const txt = `${p.authors} (${p.year}). ${p.title}. ${p.journal}${p.volume ? ', ' + p.volume : ''}. https://doi.org/${p.doi}`;
        try { await navigator.clipboard.writeText(txt); b.textContent = 'Copied'; } catch (_) { b.textContent = 'Copy failed'; }
        setTimeout(() => b.textContent = 'Copy citation', 1600);
      });
      render();
    }
  })();
}
