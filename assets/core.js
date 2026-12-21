(() => {
  'use strict';
  const q = s => document.querySelector(s);
  const stops = Array.from(document.querySelectorAll('#nav-links a'));
  const instrument = q('.instrument'), link = q('#dial-link'), caption = q('#dial-caption');
  const ring = q('.graduations'), trail = q('#journey .timeline-v3');
  const covers = Array.from(document.querySelectorAll('.still'));
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, bearing = 0, pending = false, start, dragged = false;
  function draw() {
    pending = false;
    const on = document.documentElement.dataset.motion === 'on' && !reduced.matches;
    const clamp = value => Math.max(0, Math.min(1, value));
    const progress = el => {
      const box = el.getBoundingClientRect();
      return clamp((innerHeight - box.top) / (innerHeight + box.height));
    };
    const arc = on ? bearing + 110 * progress(instrument) : 0;
    const fill = trail && on ? clamp((progress(trail) - .12) * 1.55) : 1;
    const offsets = covers.map(el => on ? 4 * progress(el.parentElement) - 2 : 0);
    ring.style.setProperty('--bearing', arc + 'deg');
    if (trail) trail.style.setProperty('--trail', String(fill));
    covers.forEach((el,i) => el.style.setProperty('--lift', offsets[i] + '%'));
  }
  function schedule() {
    if (!pending) {
      pending = true;
      requestAnimationFrame(draw);
    }
  }
  function turn(direction) {
    index = (index + direction + stops.length) % stops.length;
    bearing += direction * 360 / stops.length;
    const item = stops[index];
    link.href = caption.href = item.getAttribute('href');
    link.setAttribute('aria-label', 'Jump to ' + item.textContent);
    caption.textContent = String(index + 1).padStart(2,'0') + ' / ' + item.textContent + ' ↓';
    schedule();
  }
  ['#back-stop','#next-stop'].forEach((id,i) => {
    q(id).hidden = false;
    q(id).addEventListener('click', () => turn(i ? 1 : -1));
  });
  q('.press-panel').addEventListener('keydown', e => {
    if (!['ArrowLeft','ArrowRight'].includes(e.key) || e.altKey || e.metaKey) return;
    e.preventDefault();
    turn(e.key === 'ArrowRight' ? 1 : -1);
  });
  instrument.addEventListener('pointerdown', e => {
    dragged = false;
    start = e.isPrimary ? e : null;
  });
  instrument.addEventListener('pointercancel', () => { start = null; });
  instrument.addEventListener('pointerup', e => {
    if (!start || start.pointerId !== e.pointerId) return;
    const dx = e.clientX - start.clientX, dy = e.clientY - start.clientY;
    start = null;
    if (Math.abs(dx) > Math.max(36, Math.abs(dy)*1.4)) {
      dragged = true;
      turn(dx < 0 ? 1 : -1);
    }
  });
  link.addEventListener('click', e => { if (dragged && e.detail) e.preventDefault(); });
  window.addEventListener('scroll',schedule,{passive:true});
  window.addEventListener('resize',schedule);
  reduced.addEventListener('change',schedule);
  new MutationObserver(schedule).observe(document.documentElement,{attributes:true,attributeFilter:['data-motion']});
  turn(0);
  const missed = q('#missed');
  if (missed) {
    const update = () => {
      const count = Number(missed.value);
      const total = 50 + count;
      const needed = Math.max(0, Math.ceil((75 * total - 3600) / 25));
      q('#scenario-result').textContent = count + ' missed · ' + (3600 / total).toFixed(1) + '% projected';
      q('#recovery').textContent = 'Attend the next ' + needed + ' classes to reach 75%.';
    };
    missed.disabled = false;
    missed.addEventListener('input',update);
    update();
  }
  const panel = q('#original'), zoom = q('#zoom'), frame = q('.viewport');
  const open = q('.enlarge'), original = q('.badge-print img');
  if (!panel.showModal) return;
  open.hidden = false;
  function resize(actual) {
    zoom.setAttribute('aria-pressed', String(actual));
    zoom.textContent = actual ? 'Fit to screen' : 'Actual size';
    frame.classList.toggle('actual', actual);
    frame.scrollTop = frame.scrollLeft = 0;
  }
  let trigger = open;
  function preview(source, from) {
    trigger = from;
    const img = source.cloneNode();
    zoom.hidden = false;
    img.loading = 'eager';
    img.addEventListener('error', () => {
      if (frame.firstChild !== img) return;
      frame.textContent = source === original
        ? 'Image unavailable. Close this preview to use the Claude Academy verification link.'
        : 'Screenshot unavailable. Close this preview and try again.';
      zoom.hidden = true;
    });
    frame.textContent = '';
    frame.append(img);
    resize(false);
    panel.showModal();
  }
  open.addEventListener('click', () => preview(original,open));
  document.querySelectorAll('.capture').forEach(a=>a.addEventListener('click',e=>{
    e.preventDefault();
    preview(a.querySelector('img'),a);
  }));
  zoom.addEventListener('click', () => resize(!frame.classList.contains('actual')));
  q('#dismiss').addEventListener('click', () => panel.close());
  panel.addEventListener('close', () => trigger.focus());
  const badgeLink = q('.badge-print');
  if (badgeLink.protocol === 'data:') badgeLink.addEventListener('click', e => {
    e.preventDefault();
    open.click();
  });
})();
