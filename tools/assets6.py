#!/usr/bin/env python3
"""WETTERSEITE V6 Höhenmeter: assets-roh/v6/HM-H1.png -> neu/assets/img/h1-<breite>.webp (+ HM-H4-SCHIEFER -> h4-schiefer).
Zwischenlösung (nur lokal, solange Storyboard-Fotos rendern): x-<name> aus assets-roh/4k. Nachgeschärft, Cache über Quelle+mtime."""
import os, json, glob
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(HERE, 'neu', 'assets', 'img'); CACHE = os.path.join(HERE, 'assets-roh', 'v6', '.cache.json')
WS = (960, 1280, 1920, 2560, 3840)
Q = {os.path.splitext(os.path.basename(f))[0][3:].lower(): f for f in glob.glob(os.path.join(HERE, 'assets-roh', 'v6', 'HM-*.*'))}
for n, f in {'x-o1': 'o1.png', 'x-s5': 's5.png', 'x-o3': 'o3.jpg', 'x-o7': 'o7.jpg', 'x-s1': 's1.png', 'x-s3': 's3.jpg', 'x-o6': 'o6.jpg'}.items():
    Q[n] = os.path.join(HERE, 'assets-roh', '4k', f)
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
for n, src in sorted(Q.items()):
    key = f'{src}|{os.path.getmtime(src)}'
    if cache.get(n) == key and glob.glob(os.path.join(IMG, n + '-*.webp')): continue
    im = Image.open(src).convert('RGB'); w0 = im.width
    for w in WS:
        if w > w0 * 1.02 and w != WS[0] and not (w == WS[-1] and w0 >= 3200): continue   # 3584er-Quelle: volle Breite als -3840
        ww = min(w, w0); r = im.resize((ww, round(im.height * ww / w0)), Image.LANCZOS) if ww != w0 else im.copy()
        r.filter(ImageFilter.UnsharpMask(radius=1.6 if ww >= 1920 else 1.0, percent=70, threshold=2)).save(os.path.join(IMG, f'{n}-{w}.webp'), 'WEBP', quality=82 if w >= 2560 else 80, method=5)
    cache[n] = key; print('fertig', n, im.size)
json.dump(cache, open(CACHE, 'w'))
