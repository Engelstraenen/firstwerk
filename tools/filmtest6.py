#!/usr/bin/env python3
"""WETTERSEITE V6: alle Sinkflug-Filme in WebKit (iPhone) prüfen. Braucht einen Range-fähigen Server
(npx http-server neu -p 4397). Je Station: an 20 % der Haltezeit springen, 6 s warten, currentTime > 0 und readyState 4."""
import sys
from playwright.sync_api import sync_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:4397/'
J = "(n)=>{const v=document.querySelector(`#hm figure[data-n='${n}'] video`);return v?{t:+v.currentTime.toFixed(2),rs:v.readyState,src:v.currentSrc.split('/').pop().split('?')[0]}:null}"
ST = {'h1': 1, 'h3': 3, 'h5': 5, 'h7': 7, 'h8': 8}
fehler = 0
with sync_playwright() as p:
    b = p.webkit.launch(); c = b.new_context(**p.devices['iPhone 13']); pg = c.new_page()
    pg.goto(URL, wait_until='domcontentloaded', timeout=90000); pg.wait_for_timeout(4000)
    for n, k in ST.items():
        pg.evaluate(f"(()=>{{const s=document.getElementById('hm');scrollTo(0,s.offsetTop+({k-1}+.2)/8*(s.offsetHeight-innerHeight))}})()")
        pg.wait_for_timeout(6000)
        r = pg.evaluate(J, n); ok = bool(r and r['t'] > 0 and r['rs'] >= 3); fehler += not ok
        print(n, r, 'ok' if ok else 'FEHLER', flush=True)
    b.close()
sys.exit(1 if fehler else 0)
