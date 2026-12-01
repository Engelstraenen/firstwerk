#!/usr/bin/env python3
"""WETTERSEITE V6 Höhenmeter-Prüfung: python3 tools/check6.py [url] [ausgabe]. Je Viewport 9 Stationen + Stimmen + Fuß:
Querscroll, Konsolenfehler, Text < 12,5 px, Texte außerhalb, Kopfzeile; Screenshots für die Abnahme."""
import os, sys, json
from playwright.sync_api import sync_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:4396/'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'pruef6'; os.makedirs(OUT, exist_ok=True)
VPS = [(1440, 900), (1280, 800), (1081, 800), (1600, 900), (390, 844), (360, 740), (430, 932), (844, 390)]
PROBE = r"""() => { const W=innerWidth,H=innerHeight,o={quer:document.documentElement.scrollWidth>W+1,klein:[],raus:[],kopf:0};
 const sichtbar=e=>{for(let x=e;x&&x.nodeType===1;x=x.parentElement){const s=getComputedStyle(x);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.2)return false;}return true};
 document.querySelectorAll('h1,h2,h3,p,a,button,span,label,small,b,li').forEach(e=>{ if(!e.innerText||!e.innerText.trim()||e.children.length>3)return; const r=e.getBoundingClientRect(); if(r.width<2||r.bottom<0||r.top>H||!sichtbar(e))return;
   const fs=parseFloat(getComputedStyle(e).fontSize); if(fs<12.5&&!e.closest('.vh'))o.klein.push(e.innerText.trim().slice(0,30)+' '+fs);
   if(r.right>W+2||r.left<-2)o.raus.push(e.innerText.trim().slice(0,30)+' '+Math.round(r.left)+'..'+Math.round(r.right)); });
 const k=[...document.querySelectorAll('.kopf > *')].map(e=>e.getBoundingClientRect()).filter(r=>r.width>0); o.kopf=Math.round(Math.max(...k.map(r=>r.right))-W);
 return o; }"""
erg = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for w, h in VPS:
        p = b.new_page(viewport={'width': w, 'height': h}, is_mobile=w < 768, has_touch=w < 768)
        errs = []; p.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); p.on('pageerror', lambda e: errs.append(str(e)))
        p.goto(URL, wait_until='networkidle'); p.wait_for_timeout(2000)
        top, hh = p.evaluate("(()=>{const s=document.querySelector('#hm');return [s.offsetTop,s.offsetHeight]})()")
        r = {'fehler': errs, 'stellen': {}}
        stellen = [(f'st{k+1}', top + ((k + .2) / 8) * (hh - h) if k < 8 else top + hh - h) for k in range(9)]
        stellen += [('stimmen', p.evaluate("document.querySelector('#stimmen').offsetTop")), ('fuss', p.evaluate('document.documentElement.scrollHeight') - h)]
        for name, y in stellen:
            p.evaluate(f'scrollTo(0,{y})'); p.wait_for_timeout(800)
            pr = p.evaluate(PROBE)
            if pr['quer'] or pr['klein'] or pr['raus'] or pr['kopf'] > 0: r['stellen'][name] = pr
            p.screenshot(path=f'{OUT}/{w}x{h}_{name}.jpg', type='jpeg', quality=62)
        for m in ('m-sturm', 'm-job'):
            p.evaluate(f'document.getElementById("{m}").classList.add("auf")'); p.wait_for_timeout(400)
            pr = p.evaluate(PROBE)
            if pr['quer'] or pr['klein'] or pr['raus']: r['stellen'][m] = pr
            p.screenshot(path=f'{OUT}/{w}x{h}_{m}.jpg', type='jpeg', quality=62); p.evaluate(f'document.getElementById("{m}").classList.remove("auf")')
        p.evaluate('document.querySelector(".menue").classList.add("auf")'); p.wait_for_timeout(600)
        pr = p.evaluate(PROBE)
        if pr['raus'] or pr['klein']: r['stellen']['menue'] = pr
        p.screenshot(path=f'{OUT}/{w}x{h}_menue.jpg', type='jpeg', quality=62)
        for s in ['sturmschaden', 'dach-check', 'steildach', 'daemmung', 'dachfenster', 'solar', 'flachdach', 'klempner', 'karriere', 'kontakt', 'impressum', 'datenschutz']:
            p.goto(URL + s + '.html', wait_until='domcontentloaded', timeout=90000); p.wait_for_timeout(700)
            hoehe = p.evaluate('document.body.scrollHeight'); y = 0; k = 0
            while y < hoehe and k < 12:
                p.evaluate(f'scrollTo(0,{y})'); p.wait_for_timeout(350); pr = p.evaluate(PROBE)
                if pr['quer'] or pr['klein'] or pr['raus'] or pr['kopf'] > 0: r['stellen'][f'{s}@{int(y)}'] = pr
                if k == 0: p.screenshot(path=f'{OUT}/{w}x{h}_{s}.jpg', type='jpeg', quality=62)
                y += h * .9; k += 1
        erg[f'{w}x{h}'] = r; p.close()
    b.close()
print(json.dumps(erg, ensure_ascii=False, indent=1)[:6000])
