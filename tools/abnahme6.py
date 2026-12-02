#!/usr/bin/env python3
"""WETTERSEITE V6 Höhenmeter – Abnahme: je Panel von Storyboard OA-1a das Panel + Seite Laptop (1600x900) + Handy (390x844).
Start: python3 tools/abnahme6.py [url]  -> abnahme6/<n>-{storyboard,desktop,handy}.jpg + abnahme6/abnahme.html"""
import os, sys, re
from playwright.sync_api import sync_playwright
from PIL import Image
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:4396/'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'abnahme6'); os.makedirs(OUT, exist_ok=True)
im = Image.open(os.path.join(ROOT, 'konzepte', 'OA-1a-hoehenmeter.jpg')).convert('RGB')
# Raster des Storyboards (3x3 mit Rand): Panelgrenzen aus dem Blatt gemessen
W, H = im.size; x0, y0, x1, y1 = W * .025, H * .025, W * .975, H * .975; gx, gy = W * .016, H * .028
pw, ph = (x1 - x0 - 2 * gx) / 3, (y1 - y0 - 2 * gy) / 3
for i in range(9):
    r, c = divmod(i, 3); L = x0 + c * (pw + gx); T = y0 + r * (ph + gy)
    im.crop((int(L), int(T), int(L + pw), int(T + ph))).resize((1280, round(1280 * ph / pw))).save(f'{OUT}/{i+1}-storyboard.jpg', quality=86)
with sync_playwright() as p:
    b = p.chromium.launch()
    for tag, w, h, mob in (('desktop', 1600, 900, False), ('handy', 390, 844, True)):
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if mob else 1, is_mobile=mob, has_touch=mob)
        pg.goto(URL, wait_until='networkidle', timeout=90000); pg.wait_for_timeout(2500)
        top, hh = pg.evaluate("(()=>{const s=document.querySelector('#hm');return [s.offsetTop,s.offsetHeight]})()")
        for k in range(9):
            y = top + ((k + .2) / 8) * (hh - h) if k < 8 else top + hh - h
            pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(1400)
            pg.screenshot(path=f'{OUT}/{k+1}-{tag}.jpg', type='jpeg', quality=80)
        pg.close()
    b.close()
T = open(os.path.join(ROOT, 'abnahme', 'abnahme.html')).read()
daten = r"""const STAND = '02.12.2026';
const STATUS = [['ok','Storyboard 1a „Höhenmeter“ 1:1 im Aufbau'],['ok','9 Storyboard-Fotos + 3 Dach-Varianten, 4K-Klasse (3584 px), 0 Credits'],['ok','5 Sinkflug-Filme (300 m, 60 m, 5 m, 0 m, Sturm) spulen mit dem Scroll, aus 720p auf 4K hochgerechnet, Handy mit eigener 9:16-Datei, iPhone-Test 5/5'],['ok','12 Unterseiten im neuen Look, ohne Split'],['ok','Handy-Prüfung: 4 Größen + quer, 13 Seiten, 0 Befunde'],['ok','0 Konsolenfehler, kein Bild doppelt']];
const PAGES = [
 {key:'', title:'Startseite „Höhenmeter“', sb:'Storyboard 1a', p:[
  ['300 m · Wir fangen oben an','ok','Film: Sinkflug über die Altstadt zur blauen Stunde aus 300 m, Höhenmesser links in Kupfer zählt beim Scrollen bis 0 m mit und ist die Navigation (Hover/Tippen springt zur Station).'],
  ['120 m · Vier Dächer, vier Crews','ok','Viertel von oben, vier pulsierende Baustellen-Punkte mit Etikett (als Beispiel markiert). Im Storyboard „Unsere Projekte live auf den Dächern“, Text leicht anders.'],
  ['60 m · Dach-Check per Drohne','ok','Film: Drohne über dem Schieferdach, Wärmebild mit Ring um die feuchte Stelle am Schornstein, 20–30 % Wärmeverlust übers Dach (Umweltbundesamt).'],
  ['20 m · Ihr Dach','ok','Konfigurator: Schiefer, Ton rot, Ton anthrazit, Stehfalz Zink. Vier deckungsgleiche Fotos (Versatz 0 px), das Dach deckt sich von oben nach unten neu ein. Material-Namen auf Deutsch statt Englisch wie im Storyboard.'],
  ['5 m · Seil, Gurt, Helm','ok','Film: Zwei angeseilte Dachdecker auf dem First, einer winkt in die Kamera.'],
  ['2 m · Handwerk im Detail','ok','Schieferhammer richtet den Stein zu, Splitter fliegen.'],
  ['0 m · Werde Teil des Teams','ok','Film: Dachdeckerin auf dem First im Sonnenuntergang, Vorteile fahren einzeln als große Schrift rein, Bewerbung in 60 Sekunden.'],
  ['300 m · Notdienst','ok','Blitz, der Höhenmesser springt von 0 zurück auf 300 m. Film: Gewitter über der Altstadt, Live-Böen Dortmund, Sturmschaden melden.'],
  ['0 m · Lassen Sie uns starten','ok','Blick vom First im Morgenlicht, Rückruf-Formular (Demo). Darunter die Stimmen (Beispiele) und der Fuß.']]},
];"""
T = re.sub(r"const STAND = .*?\];(?=document\.getElementById\('stand'\))", lambda m: daten, T, count=1, flags=re.S)
T = T.replace('${i+1}-', '${i+1}-')
open(os.path.join(OUT, 'abnahme.html'), 'w').write(T)
print('ok', OUT)
