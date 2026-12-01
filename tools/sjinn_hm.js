// WETTERSEITE V6 Höhenmeter – sjinn-Warteschlange für GPT Image 2 (4K, Unlimited, 0 Credits) mit Storyboard als Referenz.
// Einspielen: Datei-Eingang #fwjs (Prompts-JSON) + dieses Skript per (0,eval). Höchstens HMQ.MAX eigene Aufträge gleichzeitig.
// Start: HMQ.go()  ·  Status: HMQ.s  ·  Stop: HMQ.run = 0  ·  Ergebnisse: HMQ.res()
(() => {
  const wk = new Worker(URL.createObjectURL(new Blob(['onmessage=e=>setTimeout(()=>postMessage(e.data.id),e.data.ms)'])));
  let n = 0; const cb = {}; wk.onmessage = e => { cb[e.data](); delete cb[e.data]; };
  const sleep = ms => new Promise(r => { const id = ++n; cb[id] = r; wk.postMessage({ id, ms }); });
  const Q = window.HMQ = { s: 'init', log: [], MAX: 2, P: window.HMP || {}, REF: localStorage.HMQ_REF || '', todo: JSON.parse(localStorage.HMQ_TODO || 'null') || Object.keys(window.HMP || {}) };
  const btns = () => [...document.querySelectorAll('button,[role=button]')];
  const btn = t => btns().find(b => ((b.getAttribute('aria-label') || '') + '|' + (b.title || '') + '|' + b.innerText).toLowerCase().includes(t.toLowerCase()));
  const click = async (t, w = 900) => { const b = btn(t); if (b) { b.click(); await sleep(w); } return !!b; };
  const bar = () => [...document.querySelectorAll('button')].map(b => b.innerText.trim()).filter(t => /GPT|16:9|auto|4K|2K|1K|Unlimited|credits/i.test(t)).join(' | ');
  const ok = () => /GPT Image 2/.test(bar()) && /Unlimited · On/.test(bar()) && /(^| )0 credits/.test(bar()) && /16:9/.test(bar()) && /4K/.test(bar());
  const setup = async () => {
    if (!/Unlimited · On/.test(bar())) { await click('Unlimited'); const o = [...document.querySelectorAll('*')].find(e => e.children.length === 0 && (e.innerText || '').trim() === 'No credits consumed'); o && o.click(); await sleep(900); }
    if (!/16:9/.test(bar())) { await click('Aspect ratio'); await click('16:9'); }
    if (!/4K/.test(bar())) { await click('Resolution'); await click('4K'); }
  };
  if (window.__hmObs) window.__hmObs.disconnect(); window.__hmLim = window.__hmLim || 0;
  window.__hmObs = new MutationObserver(ms => { for (const m of ms) for (const x of m.addedNodes) if (/maximum limit of 5 concurrent/.test(x.textContent || '')) { window.__hmLim++; return; } });
  window.__hmObs.observe(document.body, { childList: true, subtree: true });
  const res = () => { const o = JSON.parse(localStorage.HMQ_RES || '{}'); for (const im of document.querySelectorAll('img')) { const m = (im.alt || '').match(/^(HM-[A-Z0-9-]+) /); if (m && im.src.includes('/result/')) o[m[1]] = im.src.split('?')[0]; } localStorage.HMQ_RES = JSON.stringify(o); return o; };
  const details = async () => { const out = []; for (const e of [...document.querySelectorAll('*')].filter(e => e.children.length === 0 && (e.innerText || '').trim() === 'Generating')) { const c = e.parentElement.parentElement.parentElement; const v = c.querySelector('[aria-label="View details"],[title="View details"]'); if (!v) continue; v.click(); await sleep(1500); const t = document.body.innerText, i = t.indexOf('Prompt\n'); out.push(i >= 0 ? t.slice(i + 7, i + 40).trim() : '?'); const x = btns().find(b => /close/i.test(b.getAttribute('aria-label') || '')); x && x.click(); await sleep(800); } return out; };
  const clearRefs = async () => { for (let k = 0; k < 6; k++) { const b = [...document.querySelectorAll('button')].find(b => /^Remove Image/.test(b.getAttribute('aria-label') || '')); if (!b) break; b.click(); await sleep(500); } };
  const setRef = async src => {
    if (!document.querySelector('[role=dialog]')) await click('Add reference images', 1800);
    const dlg = document.querySelector('[role=dialog]'); if (!dlg) return 'NODLG';
    const clr = [...dlg.querySelectorAll('button')].find(b => /Clear selection/i.test(b.innerText)); if (clr) { clr.click(); await sleep(600); }
    let img = [...dlg.querySelectorAll('img')].find(i => i.src === src);
    for (let k = 0; !img && k < 8; k++) { const lm = [...dlg.querySelectorAll('button')].find(b => /Load more/i.test(b.innerText)); if (!lm) break; lm.click(); await sleep(2500); img = [...dlg.querySelectorAll('img')].find(i => i.src === src); }
    if (img) { let c = img; for (let k = 0; k < 7; k++) { c = c.parentElement; const sb = c && c.querySelector('button[aria-label^="Select image"]'); if (sb) { sb.click(); break; } } await sleep(600); }
    const use = [...dlg.querySelectorAll('button')].find(b => /^Use \d+ image|Apply selection/i.test(b.innerText.trim()));
    if (img && use && !use.disabled) { use.click(); await sleep(900); return 'ok'; }
    const x = [...dlg.querySelectorAll('button')].find(b => b.innerText.trim() === 'Cancel' || b.getAttribute('aria-label') === 'Close'); x && x.click(); await sleep(600); return 'NOIMG';
  };
  const closeDlg = async () => { const d = document.querySelector('[role=dialog]'); if (!d) return; const x = [...d.querySelectorAll('button')].find(b => b.getAttribute('aria-label') === 'Close' || b.innerText.trim() === 'Cancel'); x && x.click(); await sleep(600); };
  Q.res = res; Q.details = details; Q.bar = bar;
  Q.go = async () => {
    const my = Q.run = Date.now();
    while (Q.run === my) {
      const r = res(); Q.todo = Q.todo.filter(id => !r[id]); localStorage.HMQ_TODO = JSON.stringify(Q.todo);
      if (!Q.todo.length) { Q.s = 'fertig ' + new Date().toLocaleTimeString(); return; }
      await closeDlg();
      if (!ok()) { await setup(); if (!ok()) { Q.s = 'STOP Leiste: ' + bar(); return; } }
      const run = await details(); const mine = run.filter(x => x.startsWith('HM-'));
      const next = Q.todo.find(id => !run.some(x => x.startsWith(id + ' ')));
      if (!next || mine.length >= Q.MAX) { Q.s = 'läuft: ' + mine.join(',') + ' ' + new Date().toLocaleTimeString(); await sleep(120000); continue; }
      await clearRefs();
      if (Q.REF) { const rr = await setRef(Q.REF); if (rr !== 'ok') { Q.s = 'Referenz fehlt ' + rr; await sleep(60000); continue; } }
      if (!ok()) { Q.s = 'STOP vor Klick: ' + bar(); return; }
      const ta = document.querySelector('textarea'); const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
      set.call(ta, ''); ta.dispatchEvent(new Event('input', { bubbles: true })); await sleep(300);
      set.call(ta, next + ' ' + Q.P[next]); ta.dispatchEvent(new Event('input', { bubbles: true })); await sleep(1200);
      const l0 = window.__hmLim; const g = [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Generate'); g && g.click(); await sleep(9000);
      if (window.__hmLim > l0) { Q.s = 'Konto voll ' + new Date().toLocaleTimeString(); await sleep(90000); continue; }
      const after = await details();
      if (after.some(x => x.startsWith(next + ' '))) { Q.log.push(next + ' angenommen ' + new Date().toLocaleTimeString()); Q.s = 'gesendet ' + next; await sleep(20000); }
      else { Q.s = 'nicht angenommen ' + next + ' ' + new Date().toLocaleTimeString(); await sleep(90000); }
    }
  };
  return 'HMQ bereit, ' + Q.todo.length + ' offen';
})();
