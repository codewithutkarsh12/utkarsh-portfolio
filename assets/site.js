(() => {
  'use strict';
  const root = document.documentElement;
  const $ = selector => document.querySelector(selector);
  root.classList.add('js');
  const motion = $('#motion'), menu = $('#menu'), nav = $('#nav-links');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const applyMotion = paused => {
    root.dataset.motion = paused ? 'off' : 'on';
    motion.setAttribute('aria-pressed', String(paused));
    motion.setAttribute('aria-label', paused ? 'Resume motion' : 'Pause motion');
    motion.title = paused ? 'Resume motion' : 'Pause motion';
    motion.textContent = paused ? '▶' : 'Ⅱ';
  };
  motion.hidden = false;
  applyMotion(preference.matches);
  motion.addEventListener('click', () => applyMotion(root.dataset.motion !== 'off'));
  preference.addEventListener('change', e => applyMotion(e.matches));
  function closeMenu() {
    nav.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    menu.textContent = '☰';
  }
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? '×' : '☰';
  });
  nav.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); }
  });
  matchMedia('(min-width:801px)').addEventListener('change', closeMenu);
  const filters = $('.filters'), projects = [...document.querySelectorAll('.project')];
  filters.hidden = false;
  const filterStatus = $('#filter-status');
  if (filterStatus) filterStatus.textContent = `${projects.length} featured projects shown.`;
  filters.addEventListener('click', e => {
    const button = e.target.closest('[data-filter]');
    if (!button) return;
    const category = button.dataset.filter;
    filters.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    projects.forEach(p => { p.hidden = category !== 'all' && p.dataset.category !== category; });
    const status = $('#filter-status');
    if (status) status.textContent = `${projects.filter(p => !p.hidden).length} featured projects shown.`;
  });
  // Enhancements never gate readable content or essential controls.
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        entry.target.classList.toggle('is-active', entry.isIntersecting);
      }
    }, {threshold: 0.08});
    document.querySelectorAll('.story').forEach(el => observer.observe(el));
  }
  let pending = false;
  function updateScroll() {
    pending = false;
    const max = root.scrollHeight - innerHeight;
    $('#progress').style.width = `${max > 0 ? Math.max(0, Math.min(100, scrollY / max * 100)) : 0}%`;
  }
  addEventListener('scroll', () => { if (!pending) { pending = true; requestAnimationFrame(updateScroll); } }, {passive:true});
  updateScroll();
})();
