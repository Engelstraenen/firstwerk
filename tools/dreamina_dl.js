// Ein Bild je Tab herunterladen (Chrome sperrt weitere Downloads im selben Tab). FWdl3('FW5-D-B8')
window.S = ms => new Promise(r => setTimeout(r, ms));
window.FWcard = async id => { const leaf = [...document.querySelectorAll('*')].find(e => e.children.length < 3 && (e.textContent || '').includes(id + '.') && e.textContent.length < 2000); if (!leaf) return null; leaf.scrollIntoView({ block: 'start' }); await S(1800); return [...document.querySelectorAll('img')].filter(i => i.naturalWidth >= 900 && (leaf.compareDocumentPosition(i) & Node.DOCUMENT_POSITION_FOLLOWING))[0] || null; };
window.FWdl3 = async id => {
  const sc = [...document.querySelectorAll('*')].filter(e => e.scrollHeight > e.clientHeight + 200 && getComputedStyle(e).overflowY != 'visible' && e.getBoundingClientRect().left > 200);
  let im = await FWcard(id);
  for (let k = 0; !im && k < 6; k++) { sc.forEach(e => e.scrollTop = Math.max(0, e.scrollTop - 1500)); await S(1500); im = await FWcard(id); }
  if (!im) return id + ' kein Bild';
  im.click(); await S(2500);
  const ok = [...document.querySelectorAll('*')].some(e => e.offsetParent && e.children.length < 3 && (e.textContent || '').includes(id + '.') && e.getBoundingClientRect().left > 800);
  if (!ok) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return id + ' falsches Detail'; }
  const b = [...document.querySelectorAll('button')].find(b => b.offsetParent && /^Download$/i.test(b.innerText.trim())); if (!b) return id + ' kein Knopf';
  b.click(); await S(4000); document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return id + ' ok';
};
'dl geladen';
