#!/usr/bin/env python3
"""WETTERSEITE (Projekt FIRSTWERK) – baut neu/*.html. Start: python3 tools/build5.py
Bilder: neu/assets/img/<name>-<breite>.webp (fehlt eins: Element entfällt, nie Platzhalter). Filme: neu/assets/video/<name>.mp4 (+ -m.mp4 Handy)."""
import os, re, time, html
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, 'neu'); IMG = os.path.join(OUT, 'assets', 'img'); VID = os.path.join(OUT, 'assets', 'video')
VER = time.strftime('%Y%m%d%H%M')
WS = (960, 1280, 1920, 2560, 3840)

def breiten(n): return [w for w in WS if os.path.exists(os.path.join(IMG, f'{n}-{w}.webp'))]
def img(n, alt='', eager=False, sizes='100vw', cls=''):
    ws = breiten(n)
    if not ws: return ''
    ss = ', '.join(f'assets/img/{n}-{w}.webp {w}w' for w in ws)
    lad = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="assets/img/{n}-{ws[min(1,len(ws)-1)]}.webp" srcset="{ss}" sizes="{sizes}" alt="{html.escape(alt)}" {lad}>'
def film(n, poster, alt=''):
    v = os.path.join(VID, n + '.mp4')
    if not os.path.exists(v): return img(poster, alt, eager=poster in ('a1', 'b1'))
    m = f'assets/video/{n}-m.mp4?v={VER}' if os.path.exists(os.path.join(VID, n + '-m.mp4')) else f'assets/video/{n}.mp4?v={VER}'
    ws = breiten(poster); pw = 1920 if 1920 in ws else (ws[-1] if ws else 0); pst = f' poster="assets/img/{poster}-{pw}.webp"' if ws else ''
    lp = ' loop' if n in ('a1',) else ''
    ap = ' autoplay preload="auto"' if n == 'a1' else ' preload="metadata"'
    return (f'<video muted{lp} playsinline{ap}{pst} aria-label="{html.escape(alt)}">'
            f'<source src="{m}" media="(max-width: 800px)"><source src="assets/video/{n}.mp4?v={VER}"></video>')

LEIST = [  # (datei, name, kurz, kapitel)
 ('sturmschaden', 'Sturmschaden', 'Notsicherung in derselben Nacht', 2),
 ('dach-check', 'Dach-Check per Drohne', 'Erst schauen, dann steigen', 3),
 ('steildach', 'Steildach & Schiefer', 'Neu decken, reparieren', 4),
 ('daemmung', 'Dachdämmung', 'Wärme bleibt unten', 4),
 ('dachfenster', 'Dachfenster', 'Licht ins Dachgeschoss', 5),
 ('solar', 'Solar aufs Dach', 'Module, Haken, dicht', 6),
 ('flachdach', 'Flachdach', 'Abdichten, begrünen', 6),
 ('klempner', 'Dachrinne & Klempner', 'Kupfer und Zink', 7),
]

def kopf(titel, desc, preload=''):
    return f'''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{titel}</title><meta name="description" content="{html.escape(desc)}"><meta name="theme-color" content="#101418">
<link rel="preload" href="assets/fonts/newsreader.woff2?v=2" as="font" type="font/woff2" crossorigin>{preload}
<link rel="stylesheet" href="assets/css/style.css?v={VER}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23101418'/%3E%3Cpath d='M2 26 30 8' stroke='%23c8814f' stroke-width='3'/%3E%3C/svg%3E">
</head>'''

def leiste(start=False):
    return f'''<header class="kopf"><a class="logo" href="index.html" aria-label="WETTERSEITE Bedachungen, Startseite"><b>WETTERSEITE</b><small>Bedachungen</small></a>
<a class="wetter" href="sturmschaden.html" title="Live-Wetter Dortmund"><i></i>Dortmund <span class="kurz"></span><span class="lang"></span></a>
<button class="knopf" data-modal="m-sturm">Sturmschaden melden</button><button class="burger" data-menue aria-label="Menü öffnen"><span></span></button></header>
<div class="sturmband" role="status"><span>Sturmböen in Dortmund: <b data-boe></b> km/h. Schaden am Dach? Wir sichern noch heute.</span><button data-modal="m-sturm">Jetzt melden</button></div>
<div class="menue" aria-label="Menü"><button class="zu" aria-label="Menü schließen">×</button><nav>
<a href="index.html#k1"><small>00</small>Die Dachlinie</a>''' + ''.join(f'<a href="{d}.html"><small>{i+1:02d}</small>{n}</a>' for i, (d, n, k, kap) in enumerate(LEIST)) + '''
<a href="karriere.html"><small>09</small>Karriere</a><a href="index.html#k8"><small>10</small>Stimmen</a><a href="kontakt.html"><small>11</small>Kontakt</a></nav>
<aside><h3>Wasser kommt rein?</h3><p>Melden Sie den Schaden in drei Schritten. Wir rufen zurück und sichern das Dach.</p><button class="knopf" data-modal="m-sturm">Sturmschaden melden</button>
<a class="zeile" href="#" data-modal="m-job">In 60 Sekunden bewerben →</a><a class="zeile" href="kontakt.html">Dach-Check anfragen →</a></aside></div>'''

MODALE = '''<div class="modal" id="m-sturm" data-schritte role="dialog" aria-modal="true" aria-labelledby="ms-t"><div class="box"><button class="zu" aria-label="Schließen">×</button>
<h3 id="ms-t">Sturmschaden melden</h3><div class="fortschritt"><i></i></div>
<div class="schritt an"><p>Wo ist der Schaden?</p><label class="form">Straße und Hausnummer<input required autocomplete="street-address"></label><label class="form">Postleitzahl<input required inputmode="numeric" autocomplete="postal-code"></label>
<div class="chips"><button>Ziegel lose/weg</button><button>Wasser kommt rein</button><button>Baum/Ast auf dem Dach</button><button>Dachrinne abgerissen</button></div><button class="knopf" data-weiter>Weiter</button></div>
<div class="schritt"><p>Fotos vom Boden aus helfen uns, das richtige Material mitzubringen. Bitte nicht aufs Dach steigen.</p><label class="form">Fotos (optional)<input type="file" accept="image/*" multiple></label><button class="knopf" data-weiter>Weiter</button><button class="knopf hohl" data-zurueck>Zurück</button></div>
<div class="schritt"><p>Unter welcher Nummer erreichen wir Sie?</p><label class="form">Name<input required autocomplete="name"></label><label class="form">Telefon<input required type="tel" autocomplete="tel"></label><button class="knopf" data-weiter>Rückruf anfordern</button></div>
<div class="schritt"><h3>Ist notiert.</h3><p>Demo-Seite: Es wurde nichts gesendet. Im echten Betrieb ruft hier die Bereitschaft zurück.</p><p><b>Bis wir da sind:</b></p><ul class="liste"><li>Nicht aufs Dach steigen, auch nicht auf die Leiter bei Wind.</li><li>Eimer und Handtücher unter die nasse Stelle, Strom in dem Raum aus, wenn Wasser an Leuchten läuft.</li><li>Schaden vom Boden aus fotografieren, mit Datum.</li><li>Ihre Gebäudeversicherung informieren.</li></ul></div>
</div></div>
<div class="modal" id="m-job" data-schritte role="dialog" aria-modal="true" aria-labelledby="mj-t"><div class="box"><button class="zu" aria-label="Schließen">×</button>
<div class="uhr">NOCH <b>60</b> SEKUNDEN</div><h3 id="mj-t">Bewerben in 60 Sekunden</h3><div class="fortschritt"><i></i></div>
<div class="schritt an"><p>Was passt zu dir?</p><div class="chips"><button class="an">Ausbildung Dachdecker:in</button><button>Dachdecker:in (Geselle)</button><button>Vorarbeiter:in</button><button>Klempner:in</button><button>Quereinstieg</button></div><button class="knopf" data-weiter>Weiter</button></div>
<div class="schritt"><p>Wie erreichen wir dich?</p><label class="form">Vorname<input required autocomplete="given-name"></label><label class="form">Handy (Anruf oder WhatsApp)<input required type="tel" autocomplete="tel"></label><button class="knopf" data-weiter>Weiter</button></div>
<div class="schritt"><p>Wann passt ein kurzer Anruf?</p><div class="chips"><button>Morgens</button><button class="an">Nach Feierabend</button><button>Wochenende</button></div><p class="demo">Kein Anschreiben, kein Lebenslauf nötig.</p><button class="knopf" data-weiter>Abschicken</button></div>
<div class="schritt"><h3>Fertig.</h3><p>Demo-Seite: Es wurde nichts gesendet. Im echten Betrieb meldet sich hier der Meister innerhalb eines Tages.</p></div>
</div></div>'''

def fuss():
    l = ''.join(f'<a href="{d}.html">{n}</a>' for d, n, k, kap in LEIST)
    return f'''<footer class="fuss"><div class="spalten"><div><a class="logo" href="index.html"><b>WETTERSEITE</b><small>Bedachungen</small></a><p style="margin-top:16px;max-width:320px">Dachdecker in Dortmund. Wir stehen auf der Wetterseite, damit Sie auf der trockenen bleiben.</p></div>
<div><h4>Leistungen</h4>{l}</div><div><h4>Betrieb</h4><a href="karriere.html">Karriere</a><a href="#" data-modal="m-job">In 60 Sekunden bewerben</a><a href="kontakt.html">Kontakt</a><a href="index.html#k8">Stimmen</a></div>
<div><h4>Rechtliches</h4><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></div></div>
<p class="klein">Demo-Seite von Projekt EX. WETTERSEITE Bedachungen ist ein erfundener Betrieb, Bewertungen sind als Beispiel gekennzeichnet. Wetterdaten: Open-Meteo.</p></footer>
{MODALE}<script src="assets/js/site.js?v={VER}" defer></script>'''

# ---------- Startseite: die Dachlinie ----------
SZ = [
 dict(k=1, po='22% 50%', css='--ux:4%;--uy:11%', pu='40% 70%', l='92,30,80,24', lm='70,44,62,36', oben=('a1', 'Dach eines Hauses im Sturm bei Nacht'), unten=('b1', 'Kind schläft im trockenen Dachzimmer'),
  to='''<span class="kicker">Dachdecker in Dortmund</span><h1>Über Ihnen das Wetter. <em>Unter Ihnen</em> Ihr Zuhause.</h1>
<p>Wir arbeiten auf der Wetterseite, damit Sie auf der trockenen bleiben. Steildach, Flachdach, Dachfenster, Solar und Sturmschaden aus einer Hand.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap"><a class="knopf" href="#kontakt">Dach-Check anfragen</a><button class="knopf hohl" data-modal="m-sturm">Sturmschaden melden</button></div>''', ab_o=0,
  tu='<span class="kicker">Unter der Linie</span><p>Unter diesem Dach schläft jemand. Dafür decken wir es. Oben sehen Sie unsere Arbeit, unten, was Sie davon haben.</p>', ab_u=.12),
 dict(k=2, l='88,26,78,20', lm='68,42,60,35', oben=('a2', 'Zwei Dachdecker sichern ein Dach nachts mit einer Plane'), unten=('b2', 'Familie sitzt trocken im Wohnzimmer'),
  to='''<span class="kicker">01 · Sturmschaden</span><h2>Nachts um drei. Wir kommen <em>trotzdem</em>.</h2>
<p>Ziegel weg, Wasser kommt rein: Wir sichern das Dach mit Plane und Lattung, dokumentieren alles mit Fotos für die Versicherung und reparieren, sobald der Wind nachlässt.</p><button class="knopf" data-modal="m-sturm">Sturmschaden melden</button>''',
  tu='''<span class="kicker">Live · Dortmund · Stand <span data-wetterzeit>–</span> Uhr</span><p>Ab Windstärke 8, also Böen ab 62 km/h, spricht man von Sturm. Jetzt gerade: Windstärke <b data-bft>–</b>.</p>
<div class="beaufort"><div class="bahn"><span class="marke" data-t="" style="left:0"></span></div><div class="skala"><span>0</span><span>Stärke 8 · 62</span><span>Orkan · 118 km/h</span></div></div>
<span class="quelle">Beaufort-Skala · Wetterdaten Open-Meteo</span><a class="mehr" href="sturmschaden.html">So läuft ein Sturmeinsatz</a>''', lang=True),
 dict(k=3, css='--uy:9%', l='90,32,82,24', lm='70,46,62,38', oben=('a3', 'Drohne fotografiert ein beschädigtes Ziegeldach'), unten=('b3', 'Hausbesitzer sieht Drohnenfotos auf dem Tablet'),
  to='''<span class="kicker">02 · Dach-Check per Drohne</span><h2>Erst schauen. <em>Dann</em> steigen.</h2>
<p>Die Drohne fotografiert jeden Ziegel, ohne dass jemand aufs Dach muss. Sie sehen die Bilder auf dem Sofa, bevor wir ein Angebot schreiben.</p>''',
  tu='''<span class="kicker">Wie alt ist Ihr Dach?</span><div class="rechner"><label for="alter">Letzte Eindeckung vor <b id="alterWert">35 Jahre</b></label><input id="alter" type="range" min="0" max="110" value="35" aria-label="Alter des Daches in Jahren">
<div class="balken"><div data-min="40" data-max="60" data-n="Betondachstein"><span>Betondachstein</span><i></i></div><div data-min="60" data-max="80" data-n="Tonziegel"><span>Tonziegel</span><i></i></div><div data-min="100" data-max="120" data-n="Schiefer"><span>Schiefer</span><i></i></div><div data-min="20" data-max="30" data-n="Flachdach (Bitumen)"><span>Flachdach Bitumen</span><i></i></div></div>
<p id="alterSatz" style="margin-top:10px;font-size:15px"></p><span class="quelle">Richtwerte für die Lebensdauer: Betondachstein 40–60, Tonziegel 60–80, Schiefer über 100, Bitumen 20–30 Jahre, je nach Pflege</span></div><a class="mehr" href="dach-check.html">Dach-Check ansehen</a>''', lang=True),
 dict(k=4, l='86,28,78,20', lm='66,42,58,34', oben=('a4', 'Dachdecker deckt Schiefer mit dem Schieferhammer'), unten=('b4', 'Neue Dämmung zwischen den Sparren'),
  to='''<span class="kicker">03 · Steildach &amp; Dämmung</span><h2>Stein für Stein. <em>Von Hand</em> gedeckt.</h2>
<p>Naturschiefer, Tonziegel oder Betondachstein: Wir decken neu, reparieren und schließen Kehlen, Grate und Anschlüsse so, dass kein Tropfen durchkommt.</p><a class="mehr" href="steildach.html">Material vergleichen</a>''',
  tu='''<span class="kicker">Unter dem Dach</span><div class="zahl"><b>20–30 %</b><span>der Wärmeverluste eines Hauses gehen über das Dach</span></div>
<div class="diag"><div class="r"><span>Dach gedämmt</span><i style="--w:18%"></i><b>≈ 18 %</b></div><div class="r"><span>Ersparnis am Dach</span><i style="--w:70%"></i><b>50–70 %</b></div></div>
<span class="quelle">Anteil gedämmter Dächer aller Wohngebäude: co2online · Wärmeverlust und Einsparung: Umweltbundesamt</span><a class="mehr" href="daemmung.html">Dämmung erklärt</a>''', lang=True),
 dict(k=5, l='90,34,80,26', lm='68,44,60,36', oben=('a5', 'Schnee auf dem Dach mit neuem Dachfenster'), unten=('b5', 'Helles Arbeitszimmer unter dem Dachfenster'),
  to='''<span class="kicker">04 · Dachfenster</span><h2>Schnee draußen. <em>Licht</em> drinnen.</h2>
<p>Ein neues Dachfenster bauen wir mit Eindeckrahmen, Dämmung und Innenfutter in einem Gang ein. Draußen dicht, drinnen sauber verputzt.</p>''',
  tu='<span class="kicker">Unter der Linie</span><p>Aus der Abstellkammer wird ein Arbeitszimmer mit Tageslicht.</p><a class="mehr" href="dachfenster.html">Dachfenster planen</a>'),
 dict(k=6, l='88,30,80,22', lm='68,44,60,36', oben=('a6', 'Dachdecker montieren Solarmodule'), unten=('b6', 'Küche unter dem Dach am Abend'),
  to='''<span class="kicker">05 · Solar aufs Dach</span><h2>Ein Dach, das <em>Strom</em> macht.</h2>
<p>Wir setzen Dachhaken, Schienen und Module so, dass die Eindeckung dicht bleibt. Den Anschluss macht der Elektro-Partner.</p>''',
  tu='''<span class="kicker">Was ein Dach bringt</span><div class="zahl"><b><span data-zahl="980">980</span> kWh</b><span>Jahresertrag je kWp Modulleistung im deutschen Mittel</span></div>
<div class="diag"><div class="r"><span>Süddach</span><i style="--w:100%"></i><b>100 %</b></div><div class="r"><span>Ost-West-Dach</span><i style="--w:85%"></i><b>80–90 %</b></div></div>
<span class="quelle">Bundesmittel nach Fraunhofer ISE, ± 10 % je nach Region · Richtwerte</span><a class="mehr" href="solar.html">Solar aufs Dach</a>''', lang=True),
 dict(k=7, l='70,40,64,34', lm='58,46,52,40', oben=('a7', 'Dachdecker-Crew macht Pause auf dem Gerüst'), unten=('b7', 'Auszubildende biegt eine Kupferrinne'),
  to='''<span class="kicker">06 · Karriere</span><h2>Oben arbeiten. <em>Unten</em> lernen.</h2>
<p>Wir suchen Azubis, Dachdecker:innen und Klempner:innen. Feste Crew, Frühstück auf dem Gerüst, Feierabend ist Feierabend.</p><button class="knopf" data-modal="m-job">In 60 Sekunden bewerben</button>''',
  tu='<span class="kicker">In der Werkstatt</span><p>Rinnen, Kehlen, Anschlüsse: Kupfer und Zink biegen wir selbst. Die Ausbildung zur Dachdecker:in dauert drei Jahre.</p><a class="mehr" href="karriere.html">Alles zur Karriere</a>',
  extra='<div class="kinetik" aria-hidden="true"><span>Ausbildung</span><span>Feste Crew</span><span>Führerschein</span></div>', ab_u=.45),
 dict(k=8, l='84,30,78,24', lm='66,44,60,38', oben=('a8', 'Fertiges Dach am Abend'), unten=('b8', 'Familie beim Abendessen unter dem Dach'),
  to='''<span class="kicker">07 · Stimmen</span><h2>Ruhe <em>über</em> dem Kopf.</h2><p>Was Kund:innen nach dem Einsatz erzählen.</p>''',
  tu='<span class="kicker">Ihr Dach als Nächstes?</span><p>Wir kommen zum Dach-Check, schauen mit der Drohne und sagen ehrlich, ob Reparatur reicht.</p><a class="knopf" href="#kontakt">Dach-Check anfragen</a>',
  extra='''<div class="stimmen"><div class="stimme" style="left:8%">„Nachts angerufen, morgens war die Plane drauf.“<small>Beispiel · noch keine echte Bewertung</small></div>
<div class="stimme" style="left:37%;top:34px">„Die Drohnenbilder haben wir auf dem Sofa angeschaut.“<small>Beispiel · noch keine echte Bewertung</small></div>
<div class="stimme" style="left:66%;top:-20px">„Drei Wochen Baustelle, jeden Abend aufgeräumt.“<small>Beispiel · noch keine echte Bewertung</small></div></div>''', ab_u=.4),
]

def szene(s):
    ab_o, ab_u = s.get('ab_o', .05), s.get('ab_u', .25)
    lang = ' lang' if s.get('lang') else ''
    oi = film(s['oben'][0], s['oben'][0], s['oben'][1]) if os.path.exists(os.path.join(VID, s['oben'][0] + '.mp4')) else img(s['oben'][0], s['oben'][1], eager=s['k'] == 1)
    ui = img(s['unten'][0], s['unten'][1], eager=s['k'] == 1)
    kurz = ' kurz' if (s.get('lang') or s['k'] == 7) else ''
    return f'''<div class="szene{kurz}" data-k="{s['k']-1}" id="k{s['k']}" data-l="{s['l']}" data-lm="{s['lm']}" style="z-index:{s['k']};--po:{s.get('po','50% 50%')};--pu:{s.get('pu','50% 50%')};{s.get('css','')}">
<div class="unten">{ui}</div><div class="oben">{oi}</div>
<svg class="linie" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="90" x2="100" y2="30"/></svg>
<div class="txt to" data-ab="{ab_o}" data-bis=".8">{s['to']}</div><div class="txt tu{lang}" data-ab="{ab_u}" data-bis=".8">{s['tu']}</div>{s.get('extra','')}</div>'''

def pre(n):
    ws = breiten(n)
    if not ws: return ''
    return f'\n<link rel="preload" as="image" imagesrcset="{", ".join(f"assets/img/{n}-{w}.webp {w}w" for w in ws)}" imagesizes="100vw" fetchpriority="high">'

def index():
    sz = '\n'.join(szene(s) for s in SZ)
    st = ''.join(f'<button aria-label="Kapitel {i+1}"></button>' for i in range(len(SZ)))
    return kopf('WETTERSEITE Bedachungen – Dachdecker in Dortmund', 'Dachdecker in Dortmund: Sturmschaden, Dach-Check per Drohne, Steildach, Dämmung, Dachfenster, Solar. Über Ihnen das Wetter, unter Ihnen Ihr Zuhause.', pre('a1') + pre('b1')) + f'''<body>
{leiste(True)}
<main><section class="story" id="story" aria-label="Die Dachlinie"><div class="buehne">
{sz}
<svg class="kante" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" style="opacity:0;z-index:20"><line x1="0" y1="100" x2="100" y2="100"/></svg>
<button class="griff" aria-label="Dachlinie verschieben (Pfeiltasten)"></button><span class="griff-tipp">Linie ziehen: mehr Wetter, mehr Zuhause</span>
<div class="striche" role="tablist" aria-label="Kapitel">{st}</div><span class="zaehler">01 / 08</span><span class="scrolltipp">Scrollen</span>
</div></section>
<section class="ende" id="kontakt"><svg class="schraeg" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="96" x2="100" y2="4"/></svg>
<div class="raster"><div><span class="kicker">Kontakt</span><h2>Ihr Dach. <em>Unser</em> Wetter.</h2><p class="lead">Schreiben Sie uns, was am Dach los ist. Wir melden uns mit einem Termin für den Dach-Check, bei Sturmschaden noch am selben Tag.</p>
<div class="kontaktwege"><a href="#" data-modal="m-sturm"><b>Notfall</b>Sturmschaden melden</a><a href="#" data-modal="m-job"><b>Jobs</b>In 60 Sekunden bewerben</a><a href="kontakt.html"><b>Büro</b>Mo–Fr 7–16 Uhr · Dortmund</a></div></div>
<div><form class="form" data-demo><div class="chips"><button class="an">Dach-Check</button><button>Neu eindecken</button><button>Dachfenster</button><button>Solar</button><button>Dämmung</button><button>Rinne</button></div>
<label>Name<input required autocomplete="name"></label><label>Telefon oder E-Mail<input required autocomplete="email"></label><label>Straße und Ort<input autocomplete="street-address"></label><label>Was ist los?<textarea></textarea></label>
<button class="knopf" type="submit">Dach-Check anfragen</button><p class="demo">Demo-Seite: Das Formular sendet nichts.</p></form><div class="danke"><h3 class="serif" style="font-size:28px;font-weight:400">Danke.</h3><p>Demo-Seite: Es wurde nichts gesendet.</p></div></div></div></section></main>
{fuss()}<script src="assets/js/dachlinie.js?v={VER}" defer></script></body></html>'''

# ---------- Unterseiten ----------
def unterseite(datei, titel, kap, kicker, h1, lead, schritte, fakten='', diag='', faq=(), extra='', bilder=(), bild_o=None, bild_u=None):
    o, u = bild_o or f'a{kap}', bild_u or f'b{kap}'
    sch = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in schritte)
    fq = ''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in faq)
    br = ''.join(img(b, alt, sizes='(max-width:700px) 100vw, 50vw') for b, alt in bilder)
    weiter = ''.join(f'<a href="{d}.html"><small>Leistung</small>{n}</a>' for d, n, k, kp in LEIST if d != datei)[:4000]
    return kopf(f'{titel} – WETTERSEITE Bedachungen Dortmund', lead, pre(o)) + f'''<body>
{leiste()}
<main><section class="u-hero"><div class="unten">{img(u, '')}</div><div class="oben" style="clip-path:polygon(0 0,100% 0,100% 30%,0 86%)">{img(o, '', eager=True)}</div>
<svg class="linie" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="86" x2="100" y2="30"/></svg>
<div class="txt to an"><span class="kicker">{kicker}</span><h1>{h1}</h1></div><a class="zurueck" href="index.html#k{kap}">← Zurück zur Dachlinie</a></section>
<div class="u-inhalt"><section class="u-block"><h2>{lead}</h2><div class="schritte">{sch}</div></section>
{f'<section class="u-block">{fakten}{diag}</section>' if (fakten or diag) else ''}{extra}
{f'<section class="u-block"><div class="bildreihe">{br}</div></section>' if br else ''}
{f'<section class="u-block"><h2>Häufige Fragen</h2><div class="faq">{fq}</div></section>' if fq else ''}
<section class="u-block"><h2>Mehr vom Dach</h2><div class="weiter">{weiter}</div></section></div>
<section class="u-cta"><div class="u-block"><h2 class="serif" style="font-weight:400;font-size:clamp(30px,3.6vw,50px)">Ihr Dach als Nächstes?</h2><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="knopf" href="kontakt.html">Dach-Check anfragen</a><button class="knopf hohl" data-modal="m-sturm">Sturmschaden melden</button></div></div></section></main>
{fuss()}</body></html>'''

def fakt(z, t, q=''): return f'<div class="fakt"><b>{z}</b><span>{t}</span>{f"<small>{q}</small>" if q else ""}</div>'
def diagr(titel, rows, q):
    r = ''.join(f'<div class="r"><span>{a}</span><i style="--w:{w}%"></i><b>{b}</b></div>' for a, w, b in rows)
    return f'<div class="u-diag"><h3 style="font:600 18px var(--sans);margin-bottom:6px">{titel}</h3>{r}<small>{q}</small></div>'

U = {}
U['sturmschaden'] = unterseite('sturmschaden', 'Sturmschaden', 2, 'Sturmschaden · Notsicherung', 'Nachts um drei. Wir kommen <em>trotzdem</em>.',
 'Erst dicht, dann richtig repariert.', [
  ('Melden', 'Adresse, zwei Fotos vom Boden, Rückrufnummer. Mehr brauchen wir nicht.'),
  ('Sichern', 'Plane, Lattung und Sandsäcke: Das Dach ist noch in derselben Nacht dicht, wenn es sicher geht.'),
  ('Dokumentieren', 'Fotos und Notizen zu jedem Schaden, damit Ihre Versicherung alles nachvollziehen kann.'),
  ('Reparieren', 'Sobald der Wind nachlässt, ersetzen wir Ziegel, Lattung und Anschlüsse fest.')],
 fakten='<div class="fakten">' + fakt('62 km/h', 'Ab diesen Böen spricht man von Sturm (Windstärke 8).', 'Beaufort-Skala') + fakt('118 km/h', 'Ab hier gilt Wind als Orkan (Windstärke 12).', 'Beaufort-Skala') + fakt('<span data-boe>–</span> km/h', 'Böen jetzt in Dortmund, Stand <span data-wetterzeit>–</span> Uhr.', 'Open-Meteo, live') + '</div>',
 diag=diagr('Windstärken nach Beaufort', [('Stärke 8 · Sturm', 53, '62–74'), ('Stärke 9', 64, '75–88'), ('Stärke 10 · schwer', 75, '89–102'), ('Stärke 11', 87, '103–117'), ('Stärke 12 · Orkan', 100, 'ab 118')], 'Böen in km/h, Beaufort-Skala'),
 faq=[('Soll ich selbst aufs Dach?', 'Nein. Bei Wind und Nässe ist das lebensgefährlich. Fotos vom Boden und aus dem Dachfenster reichen uns.'),
      ('Zahlt das die Versicherung?', 'Das entscheidet Ihre Versicherung im Einzelfall. Wir liefern Fotos und eine genaue Aufstellung der Arbeiten, damit Sie alles einreichen können.'),
      ('Was ist, wenn Wasser durch die Decke kommt?', 'Eimer drunter, Strom in dem Raum aus, wenn Wasser an Leuchten oder Steckdosen läuft, und uns sofort melden.')],
 bilder=[('u-sturm', 'Notsicherung mit Plane im Detail')])
U['dach-check'] = unterseite('dach-check', 'Dach-Check per Drohne', 3, 'Dach-Check per Drohne', 'Erst schauen. <em>Dann</em> steigen.',
 'Sie sehen Ihr Dach, bevor wir ein Angebot schreiben.', [
  ('Termin', 'Wir kommen mit Drohne und Tablet, meist dauert der Flug unter einer halben Stunde.'),
  ('Flug', 'Die Drohne fotografiert Fläche, First, Kehlen, Kamin und Rinnen aus der Nähe.'),
  ('Gemeinsam ansehen', 'Wir gehen die Bilder mit Ihnen durch und markieren jede Stelle, die Arbeit braucht.'),
  ('Ehrliche Empfehlung', 'Reparatur, Teilsanierung oder neu decken: Sie bekommen die Bilder und die Begründung.')],
 extra='''<section class="u-block"><h2>Wie alt ist <em>Ihr</em> Dach?</h2><p class="lead">Richtwerte für die Lebensdauer der Eindeckung. Ab etwa zwei Dritteln lohnt ein genauer Blick.</p>''' +
   diagr('Lebensdauer in Jahren (Richtwerte)', [('Flachdach Bitumen', 25, '20–30'), ('Betondachstein', 50, '40–60'), ('Tonziegel', 67, '60–80'), ('Schiefer', 100, 'über 100')], 'Je nach Material, Verlegung und Pflege. Hersteller und Begutachtung vor Ort entscheiden.') + '</section>',
 faq=[('Muss dafür jemand aufs Dach?', 'Für den Check nicht. Erst wenn eine Reparatur ansteht, gehen wir gesichert hoch.'),
      ('Darf die Drohne bei mir fliegen?', 'Wir klären vor dem Flug, ob es in Ihrer Straße Einschränkungen gibt, und fliegen nur über Ihrem Grundstück.'),
      ('Bekomme ich die Fotos?', 'Ja, alle Bilder gehören Ihnen, auch wenn Sie uns nicht beauftragen.')],
 bilder=[('u-drohne', 'Drohnenbild eines Ziegeldachs von oben')])
KONF = '''<section class="u-block"><h2>Welches Material <em>passt</em>?</h2><p class="lead">Dasselbe Haus, vier Eindeckungen. Tippen Sie zum Umschalten.</p><div class="konf"><div class="bild">{imgs}</div>
<div class="wahl"><button class="an" data-info="Naturschiefer: von Hand gedeckt, sehr langlebig, typisch für Altbau und Denkmal.">Schiefer</button><button data-info="Tonziegel rot: der Klassiker im Ruhrgebiet, farbecht und robust.">Ton rot</button><button data-info="Tonziegel anthrazit: modern, ruhig, passt zu Neubau und Solar.">Ton anthrazit</button><button data-info="Stehfalz Zink: leicht, sehr dicht, auch für flache Neigungen.">Zink</button></div>
<p class="info">Naturschiefer: von Hand gedeckt, sehr langlebig, typisch für Altbau und Denkmal.</p></div></section>'''
def konf():
    ims = ''.join(img(n, alt, sizes='(max-width:1180px) 100vw, 1180px', cls='an' if i == 0 else '') for i, (n, alt) in enumerate([('k-schiefer', 'Haus mit Schieferdach'), ('k-rot', 'Haus mit rotem Tonziegeldach'), ('k-anthrazit', 'Haus mit anthrazitfarbenem Tonziegeldach'), ('k-zink', 'Haus mit Zinkdach')]))
    return KONF.replace('{imgs}', ims) if ims.count('<img') == 4 else ''
U['steildach'] = unterseite('steildach', 'Steildach & Schiefer', 4, 'Steildach · Schiefer · Ziegel', 'Stein für Stein. <em>Von Hand</em> gedeckt.',
 'Neu decken heißt: alles bis auf die Sparren.', [
  ('Abdecken', 'Alte Eindeckung, Lattung und Folie runter, Sparren prüfen.'),
  ('Unterdeckung', 'Diffusionsoffene Bahn und Konterlattung: die zweite wasserführende Ebene.'),
  ('Lattung', 'Neue Latten im Maß des gewählten Steins, Reihe für Reihe ausgerichtet.'),
  ('Eindecken', 'Ziegel, Betondachstein oder Schiefer, dazu First, Grat, Kehlen und Anschlüsse.')],
 extra=konf(),
 faq=[('Ziegel oder Schiefer?', 'Schiefer hält am längsten und ist Handarbeit, Tonziegel sind schneller gedeckt. Wir zeigen beides am Musterbrett.'),
      ('Wie lange dauert ein neues Dach?', 'Bei einem Einfamilienhaus meist zwei bis drei Wochen, je nach Wetter und Umfang.'),
      ('Können wir währenddessen im Haus wohnen?', 'Ja. Abends ist das Dach immer regensicher abgedeckt.')],
 bilder=[('u-schiefer', 'Schiefer wird mit dem Hammer zugerichtet')])
U['daemmung'] = unterseite('daemmung', 'Dachdämmung', 4, 'Dachdämmung', 'Die Wärme <em>bleibt</em> unten.',
 'Ein gedämmtes Dach hält im Winter warm und im Sommer kühl.', [
  ('Prüfen', 'Sparrenhöhe, alte Dämmung, Feuchte: Wir messen, was da ist.'),
  ('Wählen', 'Zwischensparren, Aufsparren oder oberste Geschossdecke, je nachdem, was Ihr Dach zulässt.'),
  ('Dämmen', 'Mineralwolle oder Holzfaser, fugenlos zwischen und über den Sparren.'),
  ('Abdichten', 'Dampfbremse innen luftdicht verklebt, damit keine Feuchte ins Holz zieht.')],
 fakten='<div class="fakten">' + fakt('20–30 %', 'Anteil des Dachs an den Wärmeverlusten eines Gebäudes.', 'Umweltbundesamt') + fakt('50–70 %', 'Mögliche Einsparung am Bauteil Dach durch Dämmung.', 'Umweltbundesamt') + fakt('≈ 18 %', 'der Dächer aller Wohngebäude in Deutschland sind gedämmt.', 'co2online') + '</div>',
 diag=diagr('Wo die Wärme hingeht: Anteil des Dachs', [('Dach (Spanne)', 30, '20–30 %'), ('Einsparung am Dach', 70, 'bis 70 %')], 'Umweltbundesamt, Richtwerte je nach Gebäude'),
 faq=[('Lohnt sich Dämmen nur beim Neudecken?', 'Am günstigsten ist es zusammen mit der neuen Eindeckung, weil das Dach dann ohnehin offen ist. Die oberste Geschossdecke geht auch einzeln.'),
      ('Gibt es Förderung?', 'Für energetische Sanierungen gibt es Förderprogramme. Welche passen, klärt eine Energieberatung, wir liefern die Angaben zum Dach.')],
 bilder=[('u-daemmung', 'Dämmung zwischen den Sparren im Detail')])
U['dachfenster'] = unterseite('dachfenster', 'Dachfenster', 5, 'Dachfenster', 'Schnee draußen. <em>Licht</em> drinnen.',
 'Ein Fenster, ein Tag, kein Dreck.', [
  ('Aufmaß', 'Wir messen Sparrenabstand und Raumhöhe und schlagen Größe und Lage vor.'),
  ('Öffnen', 'Ziegel, Lattung und Unterdeckung werden genau im Fensterausschnitt geöffnet.'),
  ('Einbauen', 'Fenster, Dämmrahmen und Eindeckrahmen, angeschlossen an die Unterdeckung.'),
  ('Innen fertig', 'Innenfutter und Dampfbremse, damit innen nichts beschlägt.')],
 faq=[('Brauche ich eine Genehmigung?', 'Das ist von Ort und Haus abhängig. Wir sagen Ihnen vorab, ob Sie beim Bauamt nachfragen sollten.'),
      ('Wie lange dauert der Tausch?', 'Ein Austausch in gleicher Größe ist meist an einem Tag erledigt.')],
 bilder=[('u-fenster', 'Dachfenster wird eingebaut')])
U['solar'] = unterseite('solar', 'Solar aufs Dach', 6, 'Solar aufs Dach', 'Ein Dach, das <em>Strom</em> macht.',
 'Wir bringen die Module aufs Dach, dicht und sauber.', [
  ('Dach prüfen', 'Hält die Eindeckung noch 25 Jahre? Wenn nicht, lieber erst neu decken.'),
  ('Haken setzen', 'Dachhaken auf die Sparren, Ziegel ausgeklinkt, nichts liegt lose auf.'),
  ('Schienen und Module', 'Montageschienen ausgerichtet, Module geklemmt, Kabel geschützt geführt.'),
  ('Anschluss', 'Wechselrichter und Zähler macht der Elektro-Partner.')],
 fakten='<div class="fakten">' + fakt('<span data-zahl="980">980</span> kWh', 'Jahresertrag je kWp im deutschen Mittel.', 'Fraunhofer ISE, ± 10 % je nach Region') + fakt('80–90 %', 'des Süddach-Ertrags bringt ein Ost-West-Dach.', 'Richtwerte') + '</div>',
 diag=diagr('Ertrag nach Ausrichtung', [('Süd', 100, '100 %'), ('Ost-West', 85, '80–90 %')], 'Richtwerte, abhängig von Neigung und Verschattung'),
 faq=[('Macht ihr auch die Elektrik?', 'Den elektrischen Anschluss übernimmt unser Elektro-Partner. Wir kümmern uns um alles auf dem Dach.'),
      ('Erst Dach oder erst Solar?', 'Ist die Eindeckung älter als etwa zwei Drittel ihrer Lebensdauer, lohnt es sich meist, vorher neu zu decken.')],
 bilder=[('u-solar', 'Dachhaken und Schiene im Detail')])
U['flachdach'] = unterseite('flachdach', 'Flachdach', 6, 'Flachdach', 'Flach heißt nicht <em>einfach</em>.',
 'Garage, Anbau, Gaube oder Bürodach: dicht mit Bitumen, Kunststoff oder Gründach.', [
  ('Prüfen', 'Blasen, Risse, stehendes Wasser: Wir finden die Ursache, nicht nur die Stelle.'),
  ('Aufbau', 'Dampfsperre, Gefälledämmung, Abdichtung in zwei Lagen.'),
  ('Anschlüsse', 'Attika, Lichtkuppeln, Abläufe: Hier entscheidet sich, ob das Dach dicht bleibt.'),
  ('Begrünen', 'Auf Wunsch extensive Begrünung, die Regen speichert.')],
 diag=diagr('Lebensdauer Flachdach (Richtwerte)', [('Bitumen', 50, '20–30 J.'), ('Kunststoff', 65, '25–40 J.'), ('EPDM', 100, 'über 50 J.')], 'Richtwerte je nach Verlegung und Pflege'),
 bild_o='a6', bild_u='b6', bilder=[('u-flachdach', 'Flachdach mit neuer Abdichtung')])
U['klempner'] = unterseite('klempner', 'Dachrinne & Klempner', 7, 'Dachrinne · Klempner', 'Kupfer und Zink, <em>selbst</em> gebogen.',
 'Rinnen, Fallrohre, Kehlen und Anschlüsse aus der eigenen Werkstatt.', [
  ('Aufmaß', 'Länge, Gefälle, Fallrohre: Wir messen alles am Haus.'),
  ('Werkstatt', 'Rinnen, Winkel und Anschlussbleche fertigen wir selbst aus Kupfer oder Titanzink.'),
  ('Montage', 'Rinnenhalter im richtigen Gefälle, Fallrohre dicht verbunden.'),
  ('Wartung', 'Laub raus, Halter prüfen: einmal im Jahr, am besten im Herbst.')],
 bild_o='a7', bild_u='b7', bilder=[('u-rinne', 'Kupferrinne in der Werkstatt')])
U['karriere'] = unterseite('karriere', 'Karriere', 7, 'Karriere', 'Oben arbeiten. <em>Unten</em> lernen.',
 'Wir suchen Leute, die gern draußen sind.', [
  ('Ausbildung', 'Dachdecker:in, drei Jahre. Du lernst Steildach, Flachdach, Fassade und Abdichtung.'),
  ('Feste Crew', 'Du arbeitest im selben Team, nicht jeden Tag mit anderen Leuten.'),
  ('Führerschein', 'Wir bezahlen den Führerschein, auch den für den Anhänger.'),
  ('Meisterschule', 'Wer weiter will, bekommt Zeit und Unterstützung für den Meister.')],
 extra='<section class="u-block"><h2>Bewerben dauert <em>60 Sekunden</em>.</h2><p class="lead">Kein Anschreiben, kein Lebenslauf. Job wählen, Nummer da lassen, fertig.</p><p style="margin-top:22px"><button class="knopf" data-modal="m-job">In 60 Sekunden bewerben</button></p></section>',
 faq=[('Brauche ich Erfahrung?', 'Für die Ausbildung nicht. Schwindelfrei solltest du sein, den Rest lernst du bei uns.'),
      ('Wie früh geht es los?', 'Im Sommer früh, damit wir der Mittagshitze aus dem Weg gehen. Feierabend ist Feierabend.')],
 bilder=[('u-team', 'Crew auf dem Gerüst')])

def kontakt():
    return kopf('Kontakt – WETTERSEITE Bedachungen Dortmund', 'Dach-Check anfragen oder Sturmschaden melden.', pre('a8')) + f'''<body>
{leiste()}<main><section class="u-hero" style="height:62vh;min-height:440px"><div class="unten">{img('b8','')}</div><div class="oben" style="clip-path:polygon(0 0,100% 0,100% 30%,0 86%)">{img('a8','',eager=True)}</div>
<svg class="linie" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="86" x2="100" y2="30"/></svg><div class="txt to an"><span class="kicker">Kontakt</span><h1>Ihr Dach. <em>Unser</em> Wetter.</h1></div><a class="zurueck" href="index.html#k8">← Zurück zur Dachlinie</a></section>
<section class="ende" style="padding-top:70px"><div class="raster"><div><h2>Schreiben Sie uns, was am Dach <em>los</em> ist.</h2><p class="lead">Wir melden uns mit einem Termin für den Dach-Check. Bei Sturmschaden nutzen Sie bitte die Notfall-Meldung.</p>
<div class="kontaktwege"><a href="#" data-modal="m-sturm"><b>Notfall</b>Sturmschaden melden</a><a href="#" data-modal="m-job"><b>Jobs</b>In 60 Sekunden bewerben</a><a href="#"><b>Büro</b>Mo–Fr 7–16 Uhr · Dortmund</a></div></div>
<div><form class="form" data-demo><div class="chips"><button class="an">Dach-Check</button><button>Neu eindecken</button><button>Dachfenster</button><button>Solar</button><button>Dämmung</button><button>Rinne</button></div>
<label>Name<input required autocomplete="name"></label><label>Telefon oder E-Mail<input required autocomplete="email"></label><label>Straße und Ort<input autocomplete="street-address"></label><label>Was ist los?<textarea></textarea></label><button class="knopf" type="submit">Dach-Check anfragen</button><p class="demo">Demo-Seite: Das Formular sendet nichts.</p></form>
<div class="danke"><h3 class="serif" style="font-size:28px;font-weight:400">Danke.</h3><p>Demo-Seite: Es wurde nichts gesendet.</p></div></div></div></section></main>{fuss()}</body></html>'''

def recht(datei, titel, body):
    return kopf(f'{titel} – WETTERSEITE Bedachungen', titel) + f'<body class="hell">{leiste()}<main class="recht"><h1>{titel}</h1>{body}</main>{fuss()}</body></html>'

IMPR = '<p>Dies ist eine Demo-Seite von Projekt EX. WETTERSEITE Bedachungen ist ein erfundener Betrieb und existiert nicht.</p><h2>Angaben</h2><p>Im echten Einsatz stehen hier Firmenname, Anschrift, Vertretungsberechtigte, Handwerksrolle, Kammer und Umsatzsteuer-ID des Betriebs.</p>'
DS = '<p>Diese Demo-Seite setzt keine Cookies und speichert keine Eingaben. Formulare senden nichts.</p><h2>Schriften</h2><p>Schriften werden lokal von diesem Server geladen.</p><h2>Wetterdaten</h2><p>Für die Live-Anzeige ruft Ihr Browser Wetterdaten für Dortmund bei Open-Meteo (open-meteo.com) ab. Dabei wird Ihre IP-Adresse an Open-Meteo übertragen.</p><h2>Hosting</h2><p>Die Seite liegt bei GitHub Pages (GitHub Inc.). Der Anbieter verarbeitet beim Abruf technisch notwendige Zugriffsdaten.</p>'

def main():
    seiten = {'index.html': index(), 'kontakt.html': kontakt(), 'impressum.html': recht('impressum', 'Impressum', IMPR), 'datenschutz.html': recht('datenschutz', 'Datenschutz', DS)}
    for k, v in U.items(): seiten[k + '.html'] = v
    for n, t in seiten.items():
        open(os.path.join(OUT, n), 'w').write(t)
    # interne Links prüfen
    fehl = []
    for n, t in seiten.items():
        for l in re.findall(r'href="([^"#:]+\.html)', t):
            if l not in seiten: fehl.append((n, l))
        for s in re.findall(r'(?:src|href)="(assets/[^"?]+)', t):
            if not os.path.exists(os.path.join(OUT, s)): fehl.append((n, s))
    print(len(seiten), 'Seiten', 'Fehler:', fehl or 'keine')
    open(os.path.join(OUT, '.nojekyll'), 'w').close()
if __name__ == '__main__':
    main()
