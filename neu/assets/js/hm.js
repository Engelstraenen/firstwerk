/* WETTERSEITE V6 „Höhenmeter“: ein Sinkflug von 300 m auf 0 m. Scroll -> Station + Übergang (Zoom in den Fokuspunkt = tiefer),
   Höhenmesser zählt mit, Sturm springt zurück auf 300 m (Blitz). Filme (falls vorhanden) spulen mit dem Scroll. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const sec = $('#hm'); if (!sec) return;
  const figs = $$('.st', sec), txs = $$('.tx', sec), links = $$('.skala a', sec), wert = $('[data-hoehe]', sec), blitz = $('.blitz', sec), hoehe = $('.hoehe', sec);
  const n = figs.length, H = figs.map(f => +f.dataset.h), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  const HALT = .62;                                   // Anteil je Station ohne Übergang
  let aktiv = -1, laeuft = false, I = 0, anlauf = false;
  const hochkant = () => matchMedia('(max-aspect-ratio: 2/3)').matches;
  const filmVon = f => $('video[data-film]', f);

  // Scrollstrecke je Station: Film-Stationen bekommen viel Weg (15 s Film über ~1,6 Bildschirme), Foto-Stationen wenig.
  // Abschnitt k = Station k -> k+1. Höhe des Abschnitts = Summe + 1 Bildschirm.
  const W = figs.slice(0, n - 1).map(f => filmVon(f) ? 2.6 : 1.1), SUM = W.reduce((a, b) => a + b, 0);
  const KUM = W.reduce((a, w, k) => (a.push(a[k] + w), a), [0]);
  sec.style.height = `calc(${(SUM + 1).toFixed(2)} * 100svh)`;
  const yVon = k => sec.offsetTop + (KUM[Math.max(0, Math.min(n - 1, k))] / SUM) * (sec.offsetHeight - innerHeight) + 2;

  // Filme komplett laden (fetch -> Blob), einer nach dem anderen, nächste Stationen zuerst.
  // Gestreamt blieb das Bild beim Spulen stehen (seeking) und wirkte wie ein Foto.
  const filme = figs.map(filmVon), status = new Map();
  let ladeLaeuft = false;
  function poster(v) { if (!v.poster) v.poster = hochkant() ? v.dataset.posterM : v.dataset.posterD; }
  async function lade(v) {
    status.set(v, 'laedt'); ladeLaeuft = true; const f = v.closest('figure'); f.classList.add('laedt');
    try {
      const r = await fetch(hochkant() ? v.dataset.m : v.dataset.d);
      const ges = +r.headers.get('content-length') || 0, teile = []; let da = 0;
      const rd = r.body.getReader();
      for (;;) { const { done, value } = await rd.read(); if (done) break; teile.push(value); da += value.length; if (ges) f.style.setProperty('--lade', (da / ges).toFixed(3)); }
      v.src = URL.createObjectURL(new Blob(teile, { type: 'video/mp4' })); v.preload = 'auto'; v.load();
      v.addEventListener('loadeddata', () => { f.classList.remove('laedt'); f.classList.add('bereit'); status.set(v, 'da'); tick(); }, { once: true });
    } catch (e) { status.delete(v); f.classList.remove('laedt'); }
    ladeLaeuft = false; naechster();
  }
  function naechster() {
    if (ladeLaeuft) return;
    const offen = filme.map((v, k) => [v, k]).filter(([v, k]) => v && !status.has(v) && k >= I - 1 && k <= I + 3).sort((a, b) => Math.abs(a[1] - I) - Math.abs(b[1] - I));
    if (offen.length) { poster(offen[0][0]); lade(offen[0][0]); }
  }

  // Punkte (Pins, Ring) bleiben bei object-fit:cover auf ihrer Bildstelle
  function decken() {
    const W = sec.clientWidth, Hh = innerHeight;
    figs.forEach(f => {
      const box = (window.HOCH || {})[f.dataset.n], hoch = box && matchMedia('(max-aspect-ratio: 2/3)').matches;
      const ar = hoch ? .5625 : 16 / 9, iw = Math.max(W, Hh * ar), ih = iw / ar;
      const fx = hoch ? .5 : parseFloat(f.style.getPropertyValue('--fx')) / 100, fy = hoch ? .5 : parseFloat(f.style.getPropertyValue('--fy')) / 100;
      $$('[style*="--px"]', f).forEach(p => {
        const px = parseFloat(p.style.getPropertyValue('--px')) / 100, py = parseFloat(p.style.getPropertyValue('--py')) / 100;
        if (hoch) { const q = (px - box[0]) / box[1], syh = (py * ih - (ih - Hh) * fy) / Hh; if (q < .04 || q > .96 || syh > .52) { p.hidden = true; return; } p.hidden = false; p.style.setProperty('--sx', (clamp(((q * iw) - (iw - W) * fx) / W * 100, 9, 91)).toFixed(2)); p.style.setProperty('--sy', clamp(((py * ih) - (ih - Hh) * fy) / Hh * 100, 12, 88).toFixed(2)); p.classList.toggle('links', q > .55); return; }
        p.hidden = false;
        const sx = clamp(((px * iw) - (iw - W) * fx) / W * 100, 9, 91); p.style.setProperty('--sx', sx.toFixed(2)); p.classList.toggle('links', sx > 52);
        p.style.setProperty('--sy', clamp(((py * ih) - (ih - Hh) * fy) / Hh * 100, 12, 88).toFixed(2));
      });
    });
  }

  function hoeheZw(a, b, t) { return (a + 1) * Math.pow((b + 1) / (a + 1), t) - 1; }

  function rahmen() {
    laeuft = false;
    const r = sec.getBoundingClientRect(), weg = sec.offsetHeight - innerHeight;
    const q = clamp(-r.top / Math.max(1, weg)) * SUM;
    let i = 0; while (i < n - 2 && q >= KUM[i + 1]) i++;
    const t = clamp((q - KUM[i]) / W[i]), P = q >= SUM ? n - 1 : i + t;
    if (i !== I) { I = i; naechster(); }
    const u = ease(clamp((t - HALT) / (1 - HALT))), hoch = H[i + 1] > H[i];   // Sturm: es geht wieder nach oben
    sec.style.setProperty('--p0', (P / (n - 1)).toFixed(3));
    figs.forEach((f, k) => {
      let o = 0, s = 1;
      if (k === i) { o = 1 - u; s = hoch ? 1 - .25 * u : 1 + .04 * clamp(t / HALT) + .9 * u; }
      else if (k === i + 1) { o = u; s = hoch ? 1.12 - .12 * u : 1.3 - .3 * u; }
      else if (P >= n - 1 && k === n - 1) { o = 1; }
      f.style.opacity = o.toFixed(3);
      f.style.transform = still ? '' : `scale(${s.toFixed(4)})`;
      f.classList.toggle('an', o > .5);
      const v = filme[k];
      if (v && Math.abs(k - i) <= 1) poster(v);
      if (v && v.duration && o > 0 && !(anlauf && k === 0)) { const st = +(v.dataset.start || 0), zt = k === i ? clamp(t / HALT) : 0; v.currentTime = st + zt * (v.duration - .05 - st); }
    });
    if (blitz) blitz.style.opacity = hoch ? (Math.max(0, 1 - Math.abs(u - .45) * 7) * .85).toFixed(3) : 0;
    const h = P >= n - 1 ? H[n - 1] : hoeheZw(H[i], H[i + 1], u);
    if (wert) wert.textContent = Math.round(h);
    if (hoehe) hoehe.style.setProperty('--lauf', ((300 - h) * 2.4).toFixed(1));
    const zeig = u < .3 ? i : u > .7 ? i + 1 : -1;
    if (zeig !== aktiv) {
      aktiv = zeig;
      txs.forEach((x, k) => x.classList.toggle('an', k === zeig));
      links.forEach((a, k) => a.classList.toggle('an', k === zeig));
    }
  }
  const tick = () => { if (!laeuft) { laeuft = true; requestAnimationFrame(rahmen); } };
  addEventListener('scroll', tick, { passive: true });
  addEventListener('resize', () => { decken(); tick(); });
  decken(); rahmen(); naechster();

  // Aktion ab der ersten Sekunde: Der Anlauf-Film (erste 5 s, klein) läuft sofort. Sobald der Scroll-Film komplett da ist
  // und man scrollt (oder der Anlauf zu Ende ist), übernimmt der Scroll-Film genau an dieser Stelle (kein Sprung).
  const v0 = filme[0], anl = $('video.anlauf', sec);
  if (anl && v0) {
    anlauf = true;
    const los = () => anl.play().catch(() => {});
    los(); addEventListener('touchstart', los, { once: true, passive: true }); addEventListener('pointerdown', los, { once: true });
    const uebergabe = () => {
      if (!anlauf || v0.readyState < 2 || !v0.src.startsWith('blob:')) return;
      const r = sec.getBoundingClientRect(), weg = sec.offsetHeight - innerHeight, q = clamp(-r.top / Math.max(1, weg)) * SUM;
      if (q <= 0.001 && !anl.ended) return;                      // noch oben und Anlauf läuft: weiterlaufen lassen
      const T = anl.currentTime, d = v0.duration - .05, a = q < W[0] ? clamp(q / W[0] / HALT) : 1;
      v0.dataset.start = a < 1 ? clamp((T - a * d) / (1 - a), 0, T) : 0;
      anlauf = false; v0.currentTime = T; tick();
      v0.addEventListener('seeked', () => { anl.classList.add('weg'); setTimeout(() => anl.pause(), 400); }, { once: true });
    };
    addEventListener('scroll', uebergabe, { passive: true }); anl.addEventListener('ended', uebergabe);
    v0.addEventListener('loadeddata', uebergabe);
  }

  // Höhenmesser-Links springen zur Station
  $$('a[href^="#hm-"]').forEach(a => a.addEventListener('click', e => {
    const k = +a.getAttribute('href').slice(4) - 1; if (isNaN(k)) return; e.preventDefault();
    scrollTo({ top: yVon(k), behavior: still ? 'auto' : 'smooth' });
  }));

  // Ankunft mit #hm-k (Zurück von Unterseiten) oder #stimmen
  const ziel = location.hash.match(/^#hm-(\d+)$/);
  if (ziel) requestAnimationFrame(() => scrollTo(0, yVon(+ziel[1] - 1)));

  // Dach-Konfigurator: Eindecken von oben nach unten
  const stoffe = $$('.stoffe button'), daecher = $$('.dach');
  daecher.forEach(d => { if (!d.innerHTML.trim()) { const b = stoffe.find(x => x.dataset.k === d.dataset.k); b && b.remove(); } });
  $$('.stoffe button').forEach(b => b.addEventListener('click', () => {
    $$('.stoffe button').forEach(x => { x.classList.toggle('an', x === b); x.setAttribute('aria-checked', x === b); });
    daecher.forEach(d => d.classList.toggle('an', d.dataset.k === b.dataset.k));
  }));

  // Pins: antippen zeigt nur dieses Etikett
  $$('.pin').forEach(p => p.addEventListener('click', () => $$('.pin').forEach(x => x.classList.toggle('auf', x === p))));

  // Stimmen nacheinander einblenden
  const st = $$('.stimmen-hm .hm-stimme'); let j = 0;
  if (st.length) { st[0].classList.add('an'); setInterval(() => { st[j].classList.remove('an'); j = (j + 1) % st.length; st[j].classList.add('an'); }, 4200); }

  // Aktion ab der ersten Sekunde: Startbild fährt beim Laden kurz an
  if (!still && figs[0]) figs[0].animate([{ transform: 'scale(1.12)' }, { transform: 'scale(1)' }], { duration: 1800, easing: 'cubic-bezier(.2,.7,.2,1)' });
})();
