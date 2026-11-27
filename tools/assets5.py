#!/usr/bin/env python3
"""WETTERSEITE: Rohbilder -> nachgeschärfte WebP in neu/assets/img (Cache über Quelle+mtime). Start: python3 tools/assets5.py"""
import os, json, glob
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(HERE, 'neu', 'assets', 'img'); os.makedirs(IMG, exist_ok=True)
CACHE = os.path.join(HERE, 'assets-roh', 'v5', '.cache.json')
WS = (960, 1280, 1920, 2560, 3840)
QUELLEN = {}
for f in sorted(glob.glob(os.path.join(HERE, 'assets-roh', 'v5', 'FW5-*.*'))):   # FW5-A1.png -> a1, FW5-U-DROHNE.png -> u-drohne
    n = os.path.splitext(os.path.basename(f))[0][4:].lower()
    if n.startswith('d-'): continue                      # Dreamina-2K-Fassung nur, wenn keine sjinn-4K da ist (unten)
    if n.startswith('u-') and n.endswith('b'): n = n[:-1]   # Neufassung ohne Kirchtürme ersetzt das Original
    QUELLEN[n] = f
for f in glob.glob(os.path.join(HERE, 'assets-roh', 'v5', 'FW5-D-*.*')):
    QUELLEN.setdefault(os.path.splitext(os.path.basename(f))[0][6:].lower(), f)
ALT = {'k-schiefer': 'o5a.jpg', 'k-rot': 'o5b.jpg', 'k-anthrazit': 'o5c.jpg', 'k-zink': 'o5d.jpg', 'u-schiefer': 'o2.png', 'u-team': 's4.png', 'u-sturm': 's2.jpg'}
for n, f in ALT.items():
    p = os.path.join(HERE, 'assets-roh', '4k', f)
    if os.path.exists(p): QUELLEN.setdefault(n, p)
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
for n, src in sorted(QUELLEN.items()):
    key = f'{src}|{os.path.getmtime(src)}'
    if cache.get(n) == key and glob.glob(os.path.join(IMG, n + '-*.webp')): continue
    im = Image.open(src).convert('RGB')
    w0 = im.width
    for w in WS:
        if w > w0 * 1.02 and w != WS[0]: continue
        ww = min(w, w0); h = round(im.height * ww / w0)
        r = im.resize((ww, h), Image.LANCZOS) if ww != w0 else im.copy()
        r = r.filter(ImageFilter.UnsharpMask(radius=1.6 if ww >= 1920 else 1.0, percent=70, threshold=2))
        r.save(os.path.join(IMG, f'{n}-{w}.webp'), 'WEBP', quality=82 if w >= 2560 else 80, method=5)
    cache[n] = key; print('fertig', n, im.size)
json.dump(cache, open(CACHE, 'w'))
