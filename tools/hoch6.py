#!/usr/bin/env python3
"""WETTERSEITE V6: Hochformat-Fassungen (9:16) aller Vollbild-Fotos fürs Handy (Masterfile: eigene Hochformat-Ausschnitte statt
16:9-Querformat im schmalen Streifen). Ausschnitt in voller Bildhöhe um den Fokuspunkt x, nachgeschärft, Breiten 720/1080/max.
Schreibt neu/assets/img/<name>-hoch-<breite>.webp und neu/assets/js/hoch.json ({name: [cx, cw]} als Anteil der Bildbreite,
damit Pins/Ring auf dem Handy auf derselben Bildstelle sitzen). Start: python3 tools/hoch6.py"""
import os, json, glob
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(HERE, 'neu', 'assets', 'img'); CACHE = os.path.join(HERE, 'assets-roh', 'v6', '.hoch.json')
V6 = lambda n: os.path.join(HERE, 'assets-roh', 'v6', n); V5 = lambda n: os.path.join(HERE, 'assets-roh', 'v5', n)
# name: (quelle, fokus x in %)
Q = {'h1': (V6('HM-H1.png'), 55), 'h2': (V6('HM-H2.png'), 50), 'h3': (V6('HM-H3.png'), 60), 'h4': (V6('HM-H4.png'), 58),
     'h4-schiefer': (V6('HM-H4-SCHIEFER.png'), 58), 'h4-anthrazit': (V6('HM-H4-ANTHRAZIT.png'), 58), 'h4-zink': (V6('HM-H4-ZINK.png'), 58),
     'h5': (V6('HM-H5.png'), 62), 'h6': (V6('HM-H6.png'), 52), 'h7': (V6('HM-H7.png'), 72), 'h8': (V6('HM-H8.png'), 60), 'h9': (V6('HM-H9.png'), 72),
     'a2': (V5('FW5-A2.png'), 50), 'a3': (V5('FW5-A3.png'), 50), 'a4': (V5('FW5-A4.png'), 50), 'a5': (V5('FW5-A5.png'), 50), 'a6': (V5('FW5-A6.png'), 50),
     'a7': (V5('FW5-D-A7.png'), 50), 'a8': (V5('FW5-A8.png'), 50), 'b4': (V5('FW5-B4.png'), 50), 'b7': (V5('FW5-D-B7.png'), 50),
     'u-flachdach': (V5('FW5-U-FLACHDACHB.png'), 50)}
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
boxen = {}
for n, (src, fx) in Q.items():
    if not os.path.exists(src): print('fehlt', n, src); continue
    key = f'{src}|{os.path.getmtime(src)}|{fx}'
    im = None
    if cache.get(n, {}).get('key') == key and glob.glob(os.path.join(IMG, n + '-hoch-*.webp')):
        boxen[n] = cache[n]['box']; continue
    im = Image.open(src).convert('RGB'); W, H = im.size
    cw = round(H * 9 / 16); cx = min(max(round(W * fx / 100 - cw / 2), 0), W - cw)
    c = im.crop((cx, 0, cx + cw, H))
    for w in (720, 1080, cw):
        r = c.resize((w, round(H * w / cw)), Image.LANCZOS) if w != cw else c
        r.filter(ImageFilter.UnsharpMask(radius=1.0 if w < 1080 else 1.4, percent=70, threshold=2)).save(os.path.join(IMG, f'{n}-hoch-{w}.webp'), 'WEBP', quality=80, method=5)
    boxen[n] = [round(cx / W, 4), round(cw / W, 4), cw]
    cache[n] = {'key': key, 'box': boxen[n]}; print('fertig', n, (cw, H))
json.dump(cache, open(CACHE, 'w'))
json.dump(boxen, open(os.path.join(HERE, 'neu', 'assets', 'js', 'hoch.json'), 'w'))
print(len(boxen), 'Hochformat-Fassungen')
