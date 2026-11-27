// ASTREIN Dreamina-Video V3 (26.11.2026). Laden: input#avjs + file_upload + (0,eval)(await avjs.files[0].text())
// Je Clip: Startbild per avff + AVff() auf „First frame“, dann AVgo(id). Klick nur bei Schalter an, Preis 0, nichts läuft im Hauptbereich.
window.AVP = {"FV1": {"p": "FIRSTWERK-FV1. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous shot, no cuts. Night storm over a German house: heavy slanting rain lashes the dark anthracite clay tile roof from the very first frame, water runs down the tiles in streams and sprays off the eaves, wind drives rain sideways, the two dormer windows keep glowing warm and steady, two short lightning flashes light up the clouds at about 3 s and 10 s. The camera slowly pushes in along the roof slope toward the dormer the whole time, steady, low angle. The house, the dormer, the chimney and every tile stay exactly the same; nothing appears, nothing disappears. Photorealistic, natural motion, cinematic, petrol-blue night, warm window light. Avoid: cuts, people, text, morphing tiles, flickering windows, camera shake."}, "FV2": {"p": "FIRSTWERK-FV2. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous shot, no cuts. Night, rain and wind on the roof. Both roofers stay in frame the whole time, each clipped to the rope on the ridge, helmets and head lamps on. 0\u20134 s: they pull the flapping orange tarpaulin up over the gap of missing tiles, the wind lifts its edge. 4\u20139 s: the left roofer kneels and holds the edge down while the right roofer lays a timber batten across the tarp and fixes it with a cordless screwdriver. 9\u201315 s: the tarp now lies tight and flat over the gap, rain runs off it, both roofers check the edge with their hands and the right one gives a short nod. Camera: slow handheld-steady drift from the side, always on the tarp. Exactly two roofers, exactly one tarp, one batten; nothing appears from outside the frame. Photorealistic, real technique, rain streaks in head lamp light. Avoid: cuts, extra people, thumbs up, morphing hands, tools appearing from nowhere, text."}, "FV3": {"p": "FIRSTWERK-FV3. ACTION STARTS IMMEDIATELY IN THE VERY FIRST FRAME, no still moment. One continuous shot, no cuts. A roofer on a steep roof, secured with harness and rope, works natural slate: from the first frame he trims the edge of a slate with quick precise strikes of his slate hammer on the hammer's anvil, small slate chips fly, then he places the slate into the row, nails it with the pointed end of the hammer, and reaches for the next slate from the stack beside him and trims it. His hands, the hammer and the slate stack stay in frame the whole time. Camera slowly drifts closer along the row of finished slate. Photorealistic, cool daylight, real slating technique. Avoid: cuts, extra people, morphing hands, hammer changing shape, text."}};
window.AVlog = window.AVlog || [];
window.AVsleep = ms => new Promise(r => setTimeout(r, ms));
window.AVset = (t) => { const ta = [...document.querySelectorAll('textarea')].find(e => e.offsetParent); if (!ta) return 'NOTA'; const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set; set.call(ta, ''); ta.dispatchEvent(new Event('input', { bubbles: true })); set.call(ta, t); ta.dispatchEvent(new Event('input', { bubbles: true })); return ta.value.length; };
window.AVbar = () => { const sw = [...document.querySelectorAll('[role=switch]')].find(e => e.offsetParent); if (!sw) return null; let c = sw; while (c && !/Seedance/.test(c.innerText)) c = c.parentElement; if (!c) return null; const t = c.innerText.replace(/\s+/g, ' ').trim(); return { sw, c, t, price: (t.split('Unlimited')[1] || '').trim().split(' ')[0] }; };
window.AVrej = () => (document.body.innerText.match(/run up to 1 generation/gi) || []).length;
window.AVrunning = () => [...document.querySelectorAll('*')].some(e => e.children.length === 0 && e.getBoundingClientRect().left > 400 && (/(Generating|Waiting in queue|High demand)/i.test(e.textContent || '') || /^\d{1,2}%$/.test((e.textContent || '').trim())));
window.AVhasFF = () => [...document.querySelectorAll('[aria-label="Remove · Reference"]')].filter(e => e.offsetParent).length;
window.AVff = async () => { [...document.querySelectorAll('[aria-label="Remove · Reference"]')].filter(e => e.offsetParent).forEach(e => e.click()); await AVsleep(800);
  const f = avff.files[0]; const dt = new DataTransfer(); dt.items.add(f); const tgt = [...document.querySelectorAll('div')].filter(e => e.offsetParent && (e.innerText || '').trim() === 'First frame').pop(); let el = tgt; for (let k = 0; k < 2; k++) el = el.parentElement;
  for (const t of ['dragenter', 'dragover', 'drop']) el.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true })); await AVsleep(5000); return AVhasFF(); };
window.AVgo = async (id) => {
  if (AVrunning()) return 'RUNNING'; if (AVhasFF() !== 1) return 'FF ' + AVhasFF();
  AVset(AVP[id].p); await AVsleep(1000);
  const b = AVbar(); if (!b) return 'NOBAR'; if (b.sw.getAttribute('aria-checked') !== 'true') return 'SWITCH-OFF'; if (!/720P/.test(b.t)) return 'RES ' + b.t; if (b.price !== '0') return 'PRICE ' + b.price;
  const g = [...b.c.querySelectorAll('button')].filter(x => x.offsetParent).pop(); if (!g || g.disabled) return 'NOBUTTON';
  const n0 = AVrej(); g.click(); await AVsleep(45000);
  if (AVrej() > n0) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return 'BUSY'; }
  const r = AVrunning() ? 'SENT' : 'UNSURE'; AVlog.push(id + ' ' + r + ' ' + new Date().toLocaleTimeString()); return r; };
'AV geladen';
// Warteschlange: je Clip eigenes Datei-Feld avff_<ID> (vorher per file_upload füllen). Startet erst, wenn nichts mehr läuft.
window.AVffFrom = async (inp) => { [...document.querySelectorAll('[aria-label="Remove · Reference"]')].filter(e => e.offsetParent).forEach(e => e.click()); await AVsleep(800);
  const f = inp.files[0]; const dt = new DataTransfer(); dt.items.add(f); const tgt = [...document.querySelectorAll('div')].filter(e => e.offsetParent && (e.innerText || '').trim() === 'First frame').pop(); let el = tgt; for (let k = 0; k < 2; k++) el = el.parentElement;
  for (const t of ['dragenter', 'dragover', 'drop']) el.dispatchEvent(new DragEvent(t, { dataTransfer: dt, bubbles: true, cancelable: true })); await AVsleep(6000); return AVhasFF(); };
window.AVq = async (ids) => { const run = Date.now(); window.AVqId = run; window.AVqLog = window.AVqLog || [];
  for (const id of ids) {
    if (AVlog.some(l => l.startsWith(id + ' SENT'))) continue;
    while (window.AVqId === run) {
      if (AVrunning()) { await AVsleep(60000); continue; }
      const inp = document.getElementById('avff_' + id); if (!inp || !inp.files[0]) { AVqLog.push(id + ' NOFILE'); break; }
      const n = await AVffFrom(inp); if (n !== 1) { AVqLog.push(id + ' FF' + n); await AVsleep(60000); continue; }
      const b = AVbar(); if (b && b.sw.getAttribute('aria-checked') !== 'true') { b.sw.click(); await AVsleep(1500); }
      const r = await AVgo(id); AVqLog.push(new Date().toLocaleTimeString() + ' ' + id + ' ' + r);
      if (r === 'SENT' || r === 'UNSURE') break;
      await AVsleep(180000);
    }
    if (window.AVqId !== run) return 'replaced';
  }
  return 'all sent'; };
