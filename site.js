{
  const btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', String(open));
  });
  const yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();

  const gal = document.getElementById('gallery'), lb = document.getElementById('lb');
  if (gal && lb) {
    const imgs = [...gal.querySelectorAll('img')], big = lb.querySelector('img');
    let cur = 0;
    const show = i => { cur = (i + imgs.length) % imgs.length; big.src = imgs[cur].dataset.full; big.alt = imgs[cur].alt; };
    const close = () => { lb.classList.remove('open'); gal.querySelectorAll('button')[cur].focus(); };
    gal.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; show(+b.dataset.i); lb.classList.add('open'); lb.querySelector('.lb-close').focus(); });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', () => show(cur - 1));
    lb.querySelector('.lb-next').addEventListener('click', () => show(cur + 1));
    lb.addEventListener('click', e => { if (e.target === lb) close(); });
    document.addEventListener('keydown', e => {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
  }
}
