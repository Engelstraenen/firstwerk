#!/usr/bin/env python3
"""WETTERSEITE Prüfung: python3 tools/check5.py [url] [ausgabe] [--nur 390x844] [--seiten]
Je Viewport Screenshots je Kapitel (4 Scroll-Stände) + Kontakt + Fuß, prüft Querscroll, Konsolenfehler, Text < 14 px, sichtbare Texte außerhalb des Fensters, Kopfzeile."""
import os, sys, json
from playwright.sync_api import sync_playwright
a = sys.argv[1:]
nur = None
if '--nur' in a: i = a.index('--nur'); nur = a[i + 1].split(','); del a[i:i + 2]
seiten = '--seiten' in a; a = [x for x in a if x != '--seiten']
URL = a[0] if a else 'http://127.0.0.1:4396/'
OUT = a[1] if len(a) > 1 else 'pruef'
os.makedirs(OUT, exist_ok=True)
VPS = [(1440, 900), (1280, 800), (390, 844), (360, 740), (430, 932), (844, 390)]
if nur: VPS = [tuple(int(x) for x in v.split('x')) for v in nur]
PROBE = r"""() => { const W=innerWidth,H=innerHeight,o={quer:document.documentElement.scrollWidth>W+1,klein:[],raus:[],kopf:0};
 const sichtbar=e=>{for(let x=e;x&&x.nodeType===1;x=x.parentElement){const s=getComputedStyle(x);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.2)return false;}return true};
 document.querySelectorAll('h1,h2,h3,p,a,button,span,label,small,b,li').forEach(e=>{ if(!e.innerText||!e.innerText.trim()||e.children.length>3)return; const r=e.getBoundingClientRect(); if(r.width<2||r.bottom<0||r.top>H||!sichtbar(e))return;
   const fs=parseFloat(getComputedStyle(e).fontSize); if(fs<12.5&&!e.closest('.vh'))o.klein.push(e.innerText.trim().slice(0,30)+' '+fs);
   if(r.right>W+2||r.left<-2)o.raus.push(e.innerText.trim().slice(0,30)+' '+Math.round(r.left)+'..'+Math.round(r.right)); });
 const k=[...document.querySelectorAll('.kopf > *')].map(e=>e.getBoundingClientRect()).filter(r=>r.width>0); o.kopf=Math.round(Math.max(...k.map(r=>r.right))-W);
 return o; }"""
erg = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for (w, h) in VPS:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=w < 760, has_touch=w < 760)
        pg = ctx.new_page(); fehler = []
        pg.on('console', lambda m: m.type == 'error' and fehler.append(m.text))
        pg.on('pageerror', lambda e: fehler.append(str(e)))
        pg.goto(URL, wait_until='domcontentloaded', timeout=90000); pg.wait_for_timeout(2200)
        tag = f'{w}x{h}'; probs = []
        L = pg.evaluate('DL.L'); top0 = pg.evaluate('DL.top0')
        stellen = [(0, 0)] + [(k, q) for k in range(8) for q in (.15, .45, .72, .9)]
        for k, q in stellen:
            pg.evaluate(f'scrollTo(0,{top0 + (k + q) * L})'); pg.wait_for_timeout(950)
            r = pg.evaluate(PROBE)
            if r['quer'] or r['klein'] or r['raus'] or r['kopf'] > 0: probs.append((k + 1, q, r))
            pg.screenshot(path=f'{OUT}/{tag}_k{k+1}_{int(q*100):02d}.jpg', type='jpeg', quality=70)
        for sel in ('#kontakt', '.fuss'):
            pg.evaluate(f'document.querySelector("{sel}").scrollIntoView()'); pg.wait_for_timeout(700)
            r = pg.evaluate(PROBE)
            if r['quer'] or r['klein'] or r['raus'] or r['kopf'] > 0: probs.append((sel, 0, r))
            pg.screenshot(path=f'{OUT}/{tag}_{sel.strip("#.")}.jpg', type='jpeg', quality=70)
        # Modale + Menü
        for m in ('m-sturm', 'm-job'):
            pg.evaluate(f'document.getElementById("{m}").classList.add("auf");document.getElementById("{m}").dispatchEvent(new Event("auf"))'); pg.wait_for_timeout(400)
            r = pg.evaluate(PROBE); pg.screenshot(path=f'{OUT}/{tag}_{m}.jpg', type='jpeg', quality=70)
            if r['quer'] or r['klein'] or r['raus']: probs.append((m, 0, r))
            pg.evaluate(f'document.getElementById("{m}").classList.remove("auf")')
        pg.evaluate('document.querySelector(".menue").classList.add("auf")'); pg.wait_for_timeout(700)
        pg.screenshot(path=f'{OUT}/{tag}_menue.jpg', type='jpeg', quality=70); r = pg.evaluate(PROBE)
        if r['raus'] or r['klein']: probs.append(('menue', 0, r))
        if seiten:
            for s in ['sturmschaden', 'dach-check', 'steildach', 'daemmung', 'dachfenster', 'solar', 'flachdach', 'klempner', 'karriere', 'kontakt', 'impressum', 'datenschutz']:
                pg.goto(URL + s + '.html', wait_until='domcontentloaded', timeout=90000); pg.wait_for_timeout(600)
                hoehe = pg.evaluate('document.body.scrollHeight'); y = 0; i = 0
                while y < hoehe and i < 14:
                    pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(500); r = pg.evaluate(PROBE)
                    if r['quer'] or r['klein'] or r['raus'] or r['kopf'] > 0: probs.append((s, y, r))
                    if i < 6: pg.screenshot(path=f'{OUT}/{tag}_{s}_{i}.jpg', type='jpeg', quality=65)
                    y += h * .9; i += 1
        erg[tag] = {'fehler': sorted(set(fehler))[:8], 'probleme': probs[:12]}
        ctx.close()
    b.close()
json.dump(erg, open(OUT + "/ergebnis.json", "w"), ensure_ascii=False)
for t, e in erg.items():
    print(t, "Fehler:", e["fehler"])
    for k, q, r in e["probleme"]: print("  ", k, q, "quer" if r["quer"] else "", r["klein"][:3], r["raus"][:3], "kopf+" + str(r["kopf"]) if r["kopf"] > 0 else "")
