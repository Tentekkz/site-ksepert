/* ===== НАСТРОЙКИ: номер WhatsApp для заявок (только цифры, например 77070000000) ===== */
const WHATSAPP = "77771511777";

/* Цели аналитики. В Яндекс Метрике создайте цели типа «JavaScript-событие» с этими идентификаторами:
   lead_submit — отправка заявки, whatsapp_click — нажатие кнопки WhatsApp, calc_start — начало работы с конструктором */
function track(goal) {
  try {
    const an = window.KS_AN || {};
    if (an.ym && window.ym) window.ym(an.ym, 'reachGoal', goal);
    if (window.gtag) window.gtag('event', goal);
  } catch (e) { /* аналитика не должна ломать сайт */ }
}

(() => {
  const yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;

  const hdr = document.getElementById('hdr'), bar = hdr.querySelector('.progress');
  const onScroll = () => {
    hdr.classList.toggle('scrolled', window.scrollY > 40);
    const h = document.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.width = (h > 0 ? scrollY / h * 100 : 0) + '%';
  };
  addEventListener('scroll', onScroll, { passive: true }); addEventListener('load', onScroll); onScroll();
  hdr.querySelector('.burger').addEventListener('click', () => hdr.classList.toggle('open'));
  hdr.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => hdr.classList.remove('open')));

  // поочерёдное появление карточек в сетках
  document.querySelectorAll('[data-stagger]').forEach(g => [...g.children].forEach((c, i) => {
    c.classList.add('reveal'); c.style.transitionDelay = Math.min(i, 6) * 90 + 'ms';
  }));

  // счётчики цифр
  const countUp = el => {
    const to = +el.dataset.to, fmt = n => Math.round(n).toLocaleString('ru-RU');
    if (reduce || !to) { el.textContent = fmt(to); return; }
    const t0 = performance.now(), dur = 1600;
    const step = now => {
      const k = Math.min((now - t0) / dur, 1), e = 1 - Math.pow(1 - k, 3);
      el.textContent = fmt(to * e);
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  document.querySelectorAll('.count').forEach(el => { el.textContent = '0'; });

  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in'); io.unobserve(e.target);
    e.target.querySelectorAll('.count').forEach(countUp);
  }), { threshold: .1 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // подсветка карточек за курсором
  if (fine) document.querySelectorAll('.scard,.wcard').forEach(c => c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect();
    c.style.setProperty('--mx', e.clientX - r.left + 'px'); c.style.setProperty('--my', e.clientY - r.top + 'px');
  }));

  // лёгкий параллакс на первом экране
  const hero = document.querySelector('.hero');
  if (hero && fine && !reduce) {
    const rings = hero.querySelector('.rings'), mock = hero.querySelector('.mock');
    hero.addEventListener('pointermove', e => {
      const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
      rings.style.transform = `translate(${x * -30}px,${y * -30}px)`;
      if (mock) mock.style.transform = `translate(${x * 14}px,${y * 14}px)`;
    });
  }

  // процесс: история при прокрутке
  const steps = [...document.querySelectorAll('.sstep')];
  if (steps.length) {
    const frames = document.querySelectorAll('.stage .frame'), dots = document.querySelectorAll('.sdots i');
    const setActive = i => {
      steps.forEach((s, k) => s.classList.toggle('on', k === i));
      frames.forEach((f, k) => f.classList.toggle('on', k === i));
      dots.forEach((d, k) => d.classList.toggle('on', k === i));
    };
    const so = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) setActive(+e.target.dataset.i); }),
      { rootMargin: '-45% 0px -50% 0px' });
    steps.forEach(s => so.observe(s));
  }

  // мобильная нижняя кнопка
  const mbar = document.getElementById('mbar');
  if (mbar) {
    const wa = document.getElementById('mbarWa');
    if (WHATSAPP) { wa.href = `https://wa.me/${WHATSAPP}`; wa.hidden = false; wa.addEventListener('click', () => track('whatsapp_click')); }
    const calc = document.getElementById('calc'), foot = document.querySelector('footer');
    let inView = false;
    new IntersectionObserver(es => es.forEach(e => { inView = e.isIntersecting; upd(); }), { threshold: .05 })
      .observe(calc || foot);
    const upd = () => mbar.classList.toggle('show', scrollY > innerHeight * .7 && !inView);
    addEventListener('scroll', upd, { passive: true }); upd();
  }

  // окно с лицензией
  document.querySelectorAll('[data-open]').forEach(b => b.addEventListener('click', () => {
    const d = document.getElementById(b.dataset.open);
    d.showModal(); d.addEventListener('click', e => { if (e.target === d) d.close(); }, { once: true });
  }));

  const btns = document.querySelectorAll('.tablist button'), panels = document.querySelectorAll('.tabpanel');
  btns.forEach(b => b.addEventListener('click', () => {
    btns.forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-selected', x === b); });
    panels.forEach((p, i) => p.classList.toggle('on', i == b.dataset.t));
  }));

  /* ---------- constructor ---------- */
  const C = document.getElementById('calc');
  if (!C) return;
  const I = window.KS;
  const $ = s => C.querySelector(s), $$ = s => [...C.querySelectorAll(s)];
  const types = $$('input[name=otype]'), svcs = $$('input[name=svc]'), pers = $$('input[name=per]');
  const range = $('#areaRange'), num = $('#areaNum');

  function recommend(type) {
    const rec = I.rec[type] || [];
    svcs.forEach(i => {
      i.checked = rec.includes(i.value);
      i.closest('.opt').querySelector('.rec').hidden = !rec.includes(i.value);
    });
  }
  const label = i => i.dataset.label;
  function state() {
    return {
      type: types.find(i => i.checked),
      area: num.value,
      svc: svcs.filter(i => i.checked),
      per: pers.find(i => i.checked)
    };
  }
  function render() {
    const s = state();
    $('#sType').textContent = s.type ? label(s.type) : '—';
    $('#sArea').textContent = s.area ? Number(s.area).toLocaleString('ru-RU') + ' м²' : '—';
    $('#sPer').textContent = s.per ? label(s.per) : '—';
    $('#sSvc').innerHTML = s.svc.length
      ? s.svc.map(i => `<i>${label(i)}</i>`).join('')
      : `<i class="empty">${I.t.noSvc}</i>`;
  }
  let started = false;
  C.addEventListener('change', () => { if (!started) { started = true; track('calc_start'); } });
  types.forEach(i => i.addEventListener('change', () => { recommend(i.value); render(); }));
  svcs.forEach(i => i.addEventListener('change', render));
  pers.forEach(i => i.addEventListener('change', render));
  range.addEventListener('input', () => { num.value = range.value; render(); });
  num.addEventListener('input', () => { if (+num.value >= +range.min && +num.value <= +range.max) range.value = num.value; render(); });

  const q = new URLSearchParams(location.search);
  const startType = types.find(i => i.value === q.get('o')) || types[0];
  startType.checked = true; recommend(startType.value);
  const pre = svcs.find(i => i.value === q.get('s'));
  if (pre) pre.checked = true;
  render();

  $('#lead').addEventListener('submit', e => {
    e.preventDefault();
    const f = e.target, msg = $('#formMsg'), s = state();
    msg.style.display = 'block';
    if (!f.elements.name.value.trim() || !f.elements.phone.value.trim()) { msg.textContent = I.t.need; return; }
    if (!s.svc.length) { msg.textContent = I.t.noSvc; return; }
    const text = [
      I.t.title,
      `${I.t.name}: ${f.elements.name.value}`,
      `${I.t.phone}: ${f.elements.phone.value}`,
      f.elements.company.value ? `${I.t.company}: ${f.elements.company.value}` : '',
      `${I.t.type}: ${label(s.type)}`,
      `${I.t.area}: ${s.area} м²`,
      `${I.t.svc}: ${s.svc.map(label).join(', ')}`,
      `${I.t.per}: ${label(s.per)}`
    ].filter(Boolean).join('\n');
    if (WHATSAPP) { track('lead_submit'); window.open(`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(text)}`, '_blank'); msg.textContent = I.t.sent; }
    else msg.textContent = I.t.noWa;
  });
})();
