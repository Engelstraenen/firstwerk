#!/usr/bin/env python3
"""WETTERSEITE Abnahme: je Storyboard-Panel das Panel + Seite Desktop (1600x900) + Handy (390x844) an derselben Stelle.
Start: python3 tools/abnahme5.py [url]  -> abnahme/<n>-{storyboard,desktop,handy}.jpg"""
import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:4396/'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'abnahme'); os.makedirs(OUT, exist_ok=True)
SB = os.path.join(ROOT, 'konzepte', 'v4', 'FW4-2.png')
PANELS = [(0, .45), (1, .5), (2, .5), (3, .5), (4, .5), (5, .5), (6, .55), (7, .55), ('handy', 0)]
im = Image.open(SB).convert('RGB'); W, H = im.size; pw, ph = W / 3, H / 3
for i in range(9):
    r, c = divmod(i, 3)
    im.crop((int(c * pw) + 2, int(r * ph) + 2, int((c + 1) * pw) - 2, int((r + 1) * ph) - 2)).save(f'{OUT}/{i+1}-storyboard.jpg', quality=88)
with sync_playwright() as p:
    b = p.chromium.launch()
    for tag, w, h, mob in (('desktop', 1600, 900, False), ('handy', 390, 844, True)):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
        pg.goto(URL, wait_until='domcontentloaded', timeout=90000); pg.wait_for_timeout(2500)
        L = pg.evaluate('DL.L'); t0 = pg.evaluate('DL.top0')
        for i, (k, q) in enumerate(PANELS):
            if k == 'handy':
                if mob: pg.evaluate('scrollTo(0,0)')
                else: pg.evaluate('document.getElementById("kontakt").scrollIntoView()')
            else:
                pg.evaluate(f'scrollTo(0,{t0 + (k + q) * L})')
            pg.wait_for_timeout(2600)
            pg.screenshot(path=f'{OUT}/{i+1}-{tag}.jpg', type='jpeg', quality=80)
        pg.close()
    b.close()
print('ok', OUT)
