#!/usr/bin/env python3
"""Baut BEIDE Fassungen (Masterfile V2.105): Technik = neu/*.html (build6, Sinkflug), Minimal = neu/minimal/*.html.
Minimal: gleiche Texte, Fotos, Farbwelt und Abschlussstrecke, aber ruhig: Vollbild-Hero, Raster bis 1680 px, kein Scroll-Film,
keine Einblende-Animation je Block. Unterseiten = Technik-Unterseiten mit ruhigem Stil (min.css), ohne Bewegung.
Start: python3 tools/build7.py"""
import os, re, json, glob, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build6 as h
b = h.b

NAME = 'WETTERSEITE'          # Firmenname (wird über NEU ersetzt, sobald Eugen gewählt hat)
NEU = ('HÖHENMETER', 'Von 300 Metern bis auf Ihren First: Wir arbeiten oben, damit unten alles trocken bleibt.')
MIN = os.path.join(b.OUT, 'minimal')
BOX = json.load(open(os.path.join(b.OUT, 'assets', 'js', 'hoch.json')))

def bild(n, alt, sizes='100vw', eager=False, hoch=True, cls=''):
    t = b.img(n, alt, eager=eager, sizes=sizes, cls=cls)
    if hoch and n in BOX:
        # Hero-Handybild als eigene, leichtere Datei (h1-hoch-min.webp, 1080 px, q64): LCP Slow 4G unter 2 s
        q = f'assets/img/{n}-hoch-min.webp' if eager and os.path.exists(os.path.join(b.IMG, f'{n}-hoch-min.webp')) else f'assets/img/{n}-hoch-{BOX[n][2]}.webp'
        t = f'<picture><source media="(max-width: 760px)" srcset="{q}">{t}</picture>'
    return t

def st(i):  # Daten der Station i aus build6 (Höhe, Name, Bild, Alt, Fokus, Text)
    return h.ST[i]

def text(i):
    """Stationstext ohne die Teile, die nur im Sinkflug Sinn haben."""
    t = st(i)[5]
    if i: t = re.sub(r'<span class="kicker">(?:\d+ m|Sturm) · ', '<span class="kicker">', t)  # Höhe steht schon als Randmarke
    t = t.replace('href="#hm-9"', 'href="#hm-9"')
    t = t.replace('Tippen Sie auf eine Baustelle, um zu sehen, was dort passiert.', 'Vier Baustellen, vier Gewerke, ein Betrieb.')
    t = t.replace('Kommen Sie mit runter, bis auf Ihren First.', 'Steildach, Schiefer, Flachdach, Solar und Sturmschaden aus einer Hand.')
    t = re.sub(r'<div class="stoffe".*?</div>', '', t, flags=re.S)
    t = t.replace('Das Haus deckt sich vor Ihren Augen neu.', 'Dasselbe Haus in vier Eindeckungen.')
    return t

def zeile(i, bildteil, extra='', cls=''):
    hoehe, name = st(i)[0], st(i)[1]
    return f'''<section class="m-st {cls}" id="hm-{i+1}" aria-label="{html.escape(name)}">
<p class="m-hoehe"><b>{hoehe} m</b><span>{name}</span></p>
<figure class="m-bild">{bildteil}</figure>
<div class="m-text">{text(i)}{extra}</div></section>'''

def index():
    # 1 · Vollbild-Hero (Masterfile V2.109: auch Minimal startet randlos 100svh)
    hero = f'''<section class="m-hero" id="hm-1" aria-label="Start"><div class="m-hero-bild">{bild('h1', st(0)[3], eager=True)}</div>
<div class="m-hero-text">{text(0)}</div>
<p class="m-bildzeile" aria-hidden="true">300 m über der Altstadt · blaue Stunde</p></section>'''
    # 2 · Leistungen als Register (jede Leistung führt auf ihre Unterseite)
    reg = ''.join(f'<li><a href="{d}.html"><small>{i+1:02d}</small><b>{n}</b><span>{k}</span><i aria-hidden="true">→</i></a></li>' for i, (d, n, k, kap) in enumerate(b.LEIST))
    leistungen = f'''<section class="m-register" id="leistungen" aria-label="Leistungen"><div class="m-kopfzeile"><span class="kicker">Leistungen</span>
<h2>Alles, was ein Dach <em>braucht.</em></h2><p>Für Gewerbe und Privat. Ein Ansprechpartner vom Dach-Check bis zur letzten Rinne.</p></div><ol>{reg}</ol></section>'''
    # 3 · Stationen, ruhig gesetzt, mit Höhenangabe als Randmarke
    pins = ''.join(f'<span class="m-pin" style="left:{x}%;top:{y}%">{j+1}</span>' for j, (x, y, t, d) in enumerate(h.PINS))
    liste = '<ol class="m-baustellen">' + ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in ((t, d) for x, y, t, d in h.PINS)) + '</ol>'
    viertel = zeile(1, b.img('h2', st(1)[3], sizes='(max-width:760px) 100vw, 60vw') + f'<div class="m-pins" aria-hidden="true">{pins}</div>', liste, 'breit')
    check = zeile(2, bild('h3', st(2)[3], sizes='(max-width:760px) 100vw, 55vw'), '', 'rechts')
    mats = (('schiefer', 'Schiefer', 'Naturschiefer: von Hand gedeckt, über 100 Jahre haltbar, typisch für Altbau und Denkmal.'),
            ('', 'Ton rot', 'Tonziegel rot: der Klassiker im Ruhrgebiet, 60–80 Jahre, farbecht und robust.'),
            ('anthrazit', 'Ton anthrazit', 'Tonziegel anthrazit: modern und ruhig, 60–80 Jahre, passt zu Neubau und Solar.'),
            ('zink', 'Stehfalz Zink', 'Stehfalz Zink: leicht, sehr dicht, auch für flache Neigungen.'))
    imgs = ''.join(b.img('h4' + (f'-{k}' if k else ''), f'Einfamilienhaus mit Dach aus {n}', sizes='(max-width:760px) 100vw, 60vw', cls='an' if not k else '') for k, n, _ in mats)
    knoepfe = ''.join(f'<button{" class=\"an\"" if not k else ""} data-info="{html.escape(i)}">{n}</button>' for k, n, i in mats)
    konf = f'<div class="konf m-konf"><div class="bild">{imgs}</div><div class="wahl" aria-label="Dachmaterial">{knoepfe}</div><p class="info" aria-live="polite">{mats[1][2]}</p></div>'
    dach = f'''<section class="m-st m-material" id="hm-4" aria-label="Ihr Dach"><p class="m-hoehe"><b>20 m</b><span>Ihr Dach</span></p>
<div class="m-text">{text(3)}</div>{konf}</section>'''
    crew = zeile(4, bild('h5', st(4)[3], sizes='(max-width:760px) 100vw, 55vw'))
    hand = f'''<section class="m-band" id="hm-6" aria-label="Handwerk"><figure>{bild('h6', st(5)[3])}</figure>
<div class="m-band-text"><p class="m-hoehe"><b>2 m</b><span>Handwerk</span></p><div class="m-text">{text(5)}</div></div></section>'''
    kin = re.search(r'<div class="kin"[^>]*>(.*?)</div>', st(6)[5], flags=re.S).group(1)
    vorteile = '<ol class="m-vorteile">' + ''.join(f'<li>{re.sub(r"</?span>", "", s)}</li>' for s in re.findall(r'<span>.*?</span>', kin)) + '</ol>'
    karriere = zeile(6, bild('h7', st(6)[3], sizes='(max-width:760px) 100vw, 55vw'), '', 'rechts karriere').replace(
        re.search(r'<div class="kin".*?</div>', st(6)[5], flags=re.S).group(0), vorteile)
    sturm = f'''<section class="m-sturm" id="hm-8" aria-label="Notdienst"><div class="m-sturm-bild">{bild('h8', st(7)[3])}</div>
<div class="m-sturm-text">{text(7)}</div></section>'''
    kontakt = f'''<section class="m-kontakt" id="hm-9" aria-label="Kontakt"><figure class="m-bild">{bild('h9', st(8)[3], sizes='(max-width:760px) 100vw, 45vw')}</figure>
<div class="m-text">{text(8)}{h.FORM}</div></section>'''
    stimmen = ''.join(f'<figure><blockquote>„{q}“</blockquote><figcaption>Beispiel · noch keine echte Bewertung</figcaption></figure>' for q in (
        'Nachts angerufen, morgens war die Plane drauf.', 'Die Drohnenbilder haben wir auf dem Sofa angeschaut, bevor jemand aufs Dach musste.',
        'Drei Wochen Baustelle, jeden Abend aufgeräumt.', 'Unser Sohn hat dort seine Ausbildung angefangen und ist begeistert.'))
    stimmen = f'''<section class="m-stimmen" id="stimmen" aria-label="Stimmen"><div class="m-kopfzeile"><span class="kicker">Stimmen</span><h2>Was unten <em>ankommt.</em></h2>
<p class="quelle">Erfundener Demo-Betrieb: noch keine echten Bewertungen. Im echten Einsatz stehen hier Google-Note, Anzahl und Link zum Profil.</p></div><div class="m-zitate">{stimmen}</div></section>'''
    kopf = b.kopf(f'{NAME} Bedachungen – Dachdecker in Dortmund (ruhige Fassung)',
                  'Dachdecker in Dortmund: Dach-Check per Drohne, Steildach, Schiefer, Flachdach, Solar, Sturmschaden, Karriere.', b.pre('h1').replace('imagesizes="100vw"', 'imagesizes="100vw" media="(min-width: 761px)"')
                  + f'\n<link rel="preload" as="image" href="assets/img/h1-hoch-min.webp" media="(max-width: 760px)" fetchpriority="high">')
    return kopf + f'''<body class="min">
{b.leiste(True)}
<main>{hero}{leistungen}<div class="m-papier">{viertel}{check}{dach}</div>{crew}{hand}{karriere}{sturm}{kontakt}{stimmen}</main>{b.fuss()}</body></html>'''

def ruhig(t, name):
    """Gemeinsame Umbauten für alle Minimal-Seiten."""
    t = t.replace('</head>', f'<link rel="stylesheet" href="assets/css/min.css?v={b.VER}">\n</head>')
    t = re.sub(r'<body( class="([^"]*)")?>', lambda m: f'<body class="min {m.group(2) or ""}">', t, count=1)
    t = t.replace('<a href="index.html#hm-1"><small>00</small>Der Sinkflug</a>', '<a href="index.html"><small>00</small>Startseite</a>')
    t = t.replace('<a href="index.html#k1"><small>00</small>Die Dachlinie</a>', '<a href="index.html"><small>00</small>Startseite</a>')
    t = t.replace('index.html#k8"', 'index.html#stimmen"')
    t = re.sub(r'← Zurück zum Sinkflug', '← Zur Startseite', t)
    t = re.sub(r'<script src="assets/js/hm\.js[^"]*" defer></script>', '', t)
    t = re.sub(r'<script>window\.HOCH=.*?</script>', '', t, flags=re.S)
    t = re.sub(r'<link rel="stylesheet" href="assets/css/hm\.css[^"]*">\n?', '', t)
    # Unterseiten: Handy-Kopfbild vorladen statt der Desktop-Breiten (sonst doppelter Download, LCP 2,5 s)
    m = re.search(r'<source media="\(max-aspect-ratio: 2/3\)" srcset="(assets/img/[a-z0-9-]+-hoch-\d+\.webp)">', t)
    if m:
        t = re.sub(r'(<link rel="preload" as="image" imagesrcset="[^"]*" imagesizes="100vw")', r'\1 media="(min-aspect-ratio: 2001/3000)"', t, count=1)
        t = t.replace('</head>', f'<link rel="preload" as="image" href="{m.group(1)}" media="(max-aspect-ratio: 2/3)" fetchpriority="high">\n</head>', 1)
    # Link zur anderen Fassung (dezent im Fuß)
    t = t.replace('<p class="klein">', f'<p class="klein"><a class="fassung" href="../{name}.html">Zur Technik-Fassung mit Sinkflug</a>', 1)
    # Pfade eine Ebene höher
    t = re.sub(r'(src|href|srcset|imagesrcset|poster)="assets/', r'\1="../assets/', t)
    t = re.sub(r'(, |srcset=")assets/', r'\1../assets/', t)
    t = t.replace('url(assets/', 'url(../assets/')
    return t

def minimal():
    os.makedirs(MIN, exist_ok=True)
    open(os.path.join(MIN, 'index.html'), 'w').write(ruhig(index(), 'index'))
    for f in glob.glob(os.path.join(b.OUT, '*.html')):
        name = os.path.splitext(os.path.basename(f))[0]
        if name == 'index': continue
        t = open(f).read()
        t = t.replace(' – WETTERSEITE', ' – WETTERSEITE').replace('</title>', ' (ruhige Fassung)</title>', 1)
        open(os.path.join(MIN, name + '.html'), 'w').write(ruhig(t, name))
    open(os.path.join(MIN, '.nojekyll'), 'w').close() if not os.path.exists(os.path.join(b.OUT, '.nojekyll')) else None

def verlinken():
    """Technik-Seiten bekommen den dezenten Link zur ruhigen Fassung."""
    for f in glob.glob(os.path.join(b.OUT, '*.html')):
        name = os.path.splitext(os.path.basename(f))[0]
        t = open(f).read()
        if 'class="fassung"' in t: continue
        t = t.replace('<p class="klein">', f'<p class="klein"><a class="fassung" href="minimal/{name}.html">Zur ruhigen Fassung ohne Effekte</a>', 1)
        open(f, 'w').write(t)

def umbenennen():
    if not NEU: return
    alt_slogan = 'Wir stehen auf der Wetterseite, damit Sie auf der trockenen bleiben.'
    for f in glob.glob(os.path.join(b.OUT, '*.html')) + glob.glob(os.path.join(MIN, '*.html')):
        t = open(f).read().replace(alt_slogan, NEU[1]).replace('WETTERSEITE', NEU[0])
        open(f, 'w').write(t)

if __name__ == '__main__':
    b.main(); h.umbiegen(); verlinken(); minimal(); umbenennen()
    print('Technik:', len(glob.glob(os.path.join(b.OUT, '*.html'))), 'Seiten · Minimal:', len(glob.glob(os.path.join(MIN, '*.html'))), 'Seiten')
