#!/usr/bin/env python3
"""Prüft: kein Bild/Film doppelt (innerhalb einer Seite und seitenübergreifend), keine Zwischenbilder x-*. Start: python3 tools/dubletten6.py"""
import re, glob, os, collections
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'neu')
wo = collections.defaultdict(list); fehler = []
for f in sorted(glob.glob(os.path.join(OUT, '*.html'))):
    t = open(f).read(); n = os.path.basename(f)
    namen = [re.sub(r'-(960|1280|1920|2560|3840)$', '', m) for m in re.findall(r'assets/(?:img|video)/([a-z0-9-]+?)(?:-m)?\.(?:webp|mp4)', t)]
    for x in set(namen):
        wo[x].append(n)
        if x.startswith('x-'): fehler.append(f'Zwischenbild {x} in {n}')
for x, l in wo.items():
    if len(l) > 1: fehler.append(f'{x} auf {len(l)} Seiten: {", ".join(l)}')
print('\n'.join(fehler) or 'keine Dubletten')
