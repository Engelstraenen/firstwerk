#!/usr/bin/env python3
"""WETTERSEITE V6 „Höhenmeter“ (Storyboard OA-1a): Startseite = EIN Sinkflug von 300 m auf 0 m, Höhenmesser links ist die Navigation.
Nutzt Kopf, Menü, Modale, Fuß und Unterseiten aus build5.py, ersetzt nur die Startseite. Start: python3 tools/build6.py
Bilder: neu/assets/img/h<n>-<breite>.webp (fehlt eins, entfällt die Station nicht, sondern bekommt das Ersatzbild aus ERSATZ; nie Platzhalter)."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build5 as b

def bild(n, alt, eager=False, cls=''):
    for k in (n,) + tuple(ERSATZ.get(n, ())):
        t = b.img(k, alt, eager=eager, cls=cls)
        if t: return t
    return ''

def medium(n, alt, eager=False):
    """Scroll-Film (web_video.py --typ scroll): <n>-d.mp4 Desktop/quer, <n>-m.mp4 9:16 hochkant (Masterfile V2.99).
    Nur der erste Film lädt sofort, die anderen setzt hm.js kurz vor ihrer Station (data-lazy)."""
    d = os.path.join(b.VID, n + '-d.mp4')
    if os.path.exists(d):
        hm = os.path.exists(os.path.join(b.VID, n + '-m.mp4'))
        pd = f'assets/video/{n}-poster-d.webp'; pm = f'assets/video/{n}-poster-m.webp'
        url = lambda a: f'assets/video/{n}-{a}.mp4?v={b.VER}'
        # KEIN src im HTML: hm.js lädt die passende Datei komplett (fetch -> Blob) und setzt sie genau einmal.
        # Gestreamte all-intra-Filme blieben beim Scroll-Spulen stehen (seeking, readyState 1) = sah aus wie Fotos (Fehler 08.12.2026).
        v = (f'<video class="film" muted playsinline preload="none" data-film data-d="{url("d")}" data-m="{url("m" if hm else "d")}" '
             f'data-poster-d="{pd}" data-poster-m="{pm if hm else pd}" aria-label="{html.escape(alt)}"></video>')
        if eager:
            # Anlauf: die ersten 5 s als kleiner, normal laufender Film (Handy 2,5 MB, Laptop 3,7 MB), damit sich ab der
            # ersten Sekunde etwas bewegt, während der Scroll-Film im Hintergrund komplett lädt. hm.js übergibt dann nahtlos.
            a = lambda x: f'assets/video/{n}-anlauf-{x}.mp4?v={b.VER}'
            if os.path.exists(os.path.join(b.VID, n + '-anlauf-d.mp4')):
                v += (f'<video class="film anlauf" autoplay muted playsinline preload="auto" aria-hidden="true">'
                      f'<source media="(max-aspect-ratio: 2/3)" src="{a("m")}" type="video/mp4"><source src="{a("d")}" type="video/mp4"></video>')
            # Startbild sofort, passend zum Gerät (die anderen setzt hm.js kurz vor ihrer Station)
            v += ("<script>(function(f){var p=matchMedia('(max-aspect-ratio: 2/3)').matches?'M':'D',s=f.querySelector('video[data-film]');"
                  "f.querySelectorAll('video').forEach(function(x){x.poster=s.dataset['poster'+p]})})(document.currentScript.parentNode)</script>")
        return v + '<i class="lade" aria-hidden="true"></i>'
    return bild(n, alt, eager)

# Ersatz, solange die Storyboard-Fotos (HM-H*) noch rendern. Wird automatisch abgelöst, sobald h<n> existiert.
ERSATZ = {}  # Zwischenbilder x-* nur bis 01.12. 09:40 genutzt, jetzt alle Storyboard-Fotos da

# (höhe, name im Höhenmesser, bild, alt, fokus x/y in % für den Sinkflug, text-html)
ST = [
 (300, 'Stadt', 'h1', 'Luftbild einer Altstadt zur blauen Stunde aus 300 Metern', (55, 62), '''<span class="kicker">Dachdecker in Dortmund</span>
<h1>Wir fangen <em>oben</em> an.</h1><p>Von hier sieht man jedes Dach der Stadt. Kommen Sie mit runter, bis auf Ihren First.</p>
<div class="reihe"><a class="knopf" href="#hm-9">Dach-Check anfragen</a><button class="knopf hohl" data-modal="m-sturm">Sturmschaden melden</button></div>'''),
 (120, 'Viertel', 'h2', 'Stadtviertel von oben, auf vier Dächern arbeiten Dachdecker', (50, 50), '''<span class="kicker">120 m · Heute im Einsatz</span>
<h2>Vier Dächer. <em>Vier</em> Crews.</h2><p>Wo wir arbeiten, steht ein Gerüst mit Fangnetz. Tippen Sie auf eine Baustelle, um zu sehen, was dort passiert.</p>
<span class="quelle">Baustellen sind Beispiele</span>'''),
 (60, 'Dach-Check', 'h3', 'Drohne über einem Schieferdach, Wärmebild zeigt eine feuchte Stelle', (58, 46), '''<span class="kicker">60 m · Dach-Check per Drohne</span>
<h2>Erst schauen. <em>Dann</em> steigen.</h2><p>Die Drohne fotografiert jeden Stein, das Wärmebild zeigt, wo Feuchtigkeit sitzt. Sie sehen alles, bevor jemand aufs Dach muss.</p>
<div class="zahl"><b>20–30 %</b><span>der Wärmeverluste eines Hauses gehen über das Dach</span></div><span class="quelle">Umweltbundesamt</span>
<a class="mehr" href="dach-check.html">So läuft der Dach-Check</a>'''),
 (20, 'Ihr Dach', 'h4', 'Einfamilienhaus von schräg oben', (62, 48), '''<span class="kicker">20 m · Ihr Dach</span>
<h2>Welches Dach <em>passt</em> zu Ihnen?</h2><p>Tippen Sie ein Material an. Das Haus deckt sich vor Ihren Augen neu.</p>
<div class="stoffe" role="radiogroup" aria-label="Dachmaterial"><button role="radio" aria-checked="false" data-k="schiefer"><i style="background:#3b4148"></i>Schiefer<small>über 100 Jahre</small></button>
<button role="radio" aria-checked="true" class="an" data-k="rot"><i style="background:#b35a37"></i>Ton rot<small>60–80 Jahre</small></button>
<button role="radio" aria-checked="false" data-k="anthrazit"><i style="background:#2b2e31"></i>Ton anthrazit<small>60–80 Jahre</small></button>
<button role="radio" aria-checked="false" data-k="zink"><i style="background:#9aa3a8"></i>Stehfalz Zink<small>auch für flache Dächer</small></button></div>
<span class="quelle">Lebensdauer: Richtwerte je nach Pflege</span><a class="mehr" href="steildach.html">Material vergleichen</a>'''),
 (5, 'Crew', 'h5', 'Zwei angeseilte Dachdecker auf dem First, einer winkt', (55, 40), '''<span class="kicker">5 m · Auf Augenhöhe</span>
<h2>Seil, Gurt, Helm. <em>Immer.</em></h2><p>Auf unseren Dächern ist Absturzsicherung so normal wie der Hammer. Wer bei uns oben arbeitet, kommt abends heil wieder runter.</p>
<a class="mehr" href="dachfenster.html">Dachfenster, Gauben, Anschlüsse</a>'''),
 (2, 'Handwerk', 'h6', 'Behandschuhte Hände richten Schiefer mit dem Schieferhammer zu', (52, 50), '''<span class="kicker">2 m · Handwerk im Detail</span>
<h2>Zwei Hände. <em>Ein Hammer.</em></h2><p>Jeder Schiefer wird mit dem Hammer zugerichtet und einzeln genagelt. Kehlen, Grate und Kupferanschlüsse biegen wir selbst.</p>
<a class="mehr" href="klempner.html">Rinnen und Kupfer</a>'''),
 (0, 'Karriere', 'h7', 'Junge Dachdeckerin sitzt bei Sonnenuntergang auf dem First', (40, 50), '''<span class="kicker">0 m · Dein Platz</span>
<h2>Werde Teil <em>des Teams.</em></h2><div class="kin" aria-label="Was wir bieten"><span>Ausbildung</span><span>Feste Crew</span><span>Führerschein</span><span>Feierabend</span></div>
<div class="reihe"><button class="knopf" data-modal="m-job">In 60 Sekunden bewerben</button><a class="mehr" href="karriere.html">Alles zur Karriere</a></div>'''),
 (300, 'Notdienst', 'h8', 'Gewitter mit Blitz über der nächtlichen Altstadt', (60, 45), '''<span class="kicker">Sturm · Notdienst</span>
<h2>Sturm? Wir sind <em>sofort</em> wieder oben.</h2><p>Ziegel weg, Wasser kommt rein: Wir sichern noch in derselben Nacht mit Plane und Lattung. Böen in Dortmund jetzt: <b data-boe>–</b> km/h.</p>
<div class="reihe"><button class="knopf" data-modal="m-sturm">Sturmschaden melden</button><a class="mehr" href="sturmschaden.html">So läuft ein Sturmeinsatz</a></div>'''),
 (0, 'Kontakt', 'h9', 'Blick vom First über die Stadt im Morgenlicht', (35, 55), '''<span class="kicker">0 m · Wieder unten</span>
<h2>Lassen Sie uns <em>starten.</em></h2><p>Schreiben Sie, was am Dach los ist. Wir kommen zum Dach-Check, bei Sturmschaden noch am selben Tag.</p>'''),
]
MOBIL = {'h7': 72, 'h9': 74, 'h4': 60, 'h5': 62}  # Fokus x (%) im Hochformat
PINS = [(26, 38, 'Steildach neu', 'Schiefer, 3 Wochen'), (63, 30, 'Sturmschaden', 'Notsicherung, heute Nacht'), (56, 74, "Solar", "18 Module, Dachhaken"), (78, 62, 'Dachfenster', 'Einbau in einem Tag')]
FORM = '''<form class="form karte" data-demo><label>Telefon<input required type="tel" autocomplete="tel"></label><label>E-Mail<input type="email" autocomplete="email"></label>
<label>Was ist los?<select><option>Dach-Check</option><option>Neu eindecken</option><option>Sturmschaden</option><option>Dachfenster</option><option>Solar</option><option>Dämmung</option></select></label>
<button class="knopf" type="submit">Rückruf anfordern</button><p class="demo">Demo-Seite: Das Formular sendet nichts.</p></form><div class="danke karte"><h3>Danke.</h3><p>Demo-Seite: Es wurde nichts gesendet.</p></div>'''

def station(i, s):
    h, name, n, alt, (fx, fy), txt = s
    extra = ''
    if n == 'h2':
        extra = '<div class="pins">' + ''.join(f'<button class="pin" style="--px:{x};--py:{y}" aria-label="{t}: {d}"><i></i><span><b>{t}</b>{d}</span></button>' for x, y, t, d in PINS) + '</div>'
    if n == 'h3':
        extra = '<div class="ring" style="--px:61;--py:36" aria-hidden="true"><i></i><span>Feuchte Stelle · Schornstein</span></div>'
    if n == 'h4':
        lay = ''.join(f'<div class="dach" data-k="{k}">{bild("h4-" + k, alt, cls="") or b.img("k-" + k, alt)}</div>' for k in ('schiefer', 'anthrazit', 'zink'))
        extra = f'<div class="daecher">{lay}</div>'
    form = FORM if n == 'h9' else ''
    return (f'<figure class="st{" sturm" if n == "h8" else ""}" data-i="{i}" data-h="{h}" data-n="{n}" style="--fx:{fx}%;--fy:{fy}%{f";--fxm:{MOBIL[n]}%" if n in MOBIL else ""}">{medium(n, alt, eager=i == 0)}{extra}</figure>',
            f'<div class="tx{" mit-form" if form else ""}" data-i="{i}" id="hm-{i+1}">{txt}{form}</div>')

def index():
    teile = [station(i, s) for i, s in enumerate(ST)]
    figs = '\n'.join(t[0] for t in teile); txts = '\n'.join(t[1] for t in teile)
    skala = ''.join(f'<a href="#hm-{i+1}" data-i="{i}"><b>{h} m</b>{name}</a>' for i, (h, name, *_r) in enumerate(ST))
    stimmen = ''.join(f'<figure class="hm-stimme"><blockquote>„{q}“</blockquote><figcaption>Beispiel · noch keine echte Bewertung</figcaption></figure>' for q in (
        'Nachts angerufen, morgens war die Plane drauf.', 'Die Drohnenbilder haben wir auf dem Sofa angeschaut, bevor jemand aufs Dach musste.',
        'Drei Wochen Baustelle, jeden Abend aufgeräumt.', 'Unser Sohn hat dort seine Ausbildung angefangen und ist begeistert.'))
    return b.kopf('WETTERSEITE Bedachungen – Dachdecker in Dortmund', 'Dachdecker in Dortmund: Sinkflug von 300 Metern bis auf Ihren First. Dach-Check per Drohne, Steildach, Schiefer, Solar, Sturmschaden, Karriere.',
                  b.pre('h1') or b.pre('o1')).replace('</head>', f'<link rel="stylesheet" href="assets/css/hm.css?v={b.VER}">\n</head>') + f'''<body class="hm-seite">
{b.leiste(True)}
<main><section class="hm" id="hm" aria-label="Sinkflug von 300 Metern bis aufs Dach" style="--n:{len(ST)}"><div class="buehne">
<div class="bilder">{figs}</div><div class="blitz" aria-hidden="true"></div><div class="schleier" aria-hidden="true"></div>
<aside class="hoehe" aria-label="Höhenmesser"><div class="lineal" aria-hidden="true"></div><div class="wert"><b data-hoehe>300</b><span>m</span></div><nav class="skala">{skala}</nav></aside>
<div class="texte">{txts}</div><span class="scrolltipp" aria-hidden="true">Scrollen zum Sinkflug</span>
</div></section>
<section class="stimmen-hm" id="stimmen" aria-label="Stimmen"><div class="innen"><span class="kicker">Stimmen</span><h2>Was unten <em>ankommt.</em></h2>
<div class="laufband">{stimmen}</div><p class="quelle">Erfundener Demo-Betrieb: noch keine echten Bewertungen. Im echten Einsatz stehen hier Google-Note, Anzahl und Link zum Profil.</p></div></section>
</main>{b.fuss()}<script>window.HOCH={open(os.path.join(b.OUT, 'assets', 'js', 'hoch.json')).read() if os.path.exists(os.path.join(b.OUT, 'assets', 'js', 'hoch.json')) else '{}'};</script><script src="assets/js/hm.js?v={b.VER}" defer></script></body></html>'''

b.index = index
# Verweise der alten Dachlinie auf die Sinkflug-Stationen umbiegen (Unterseiten, Menü, Fuß)
ZURUECK = {'sturmschaden': 8, 'dach-check': 3, 'steildach': 4, 'daemmung': 3, 'dachfenster': 5, 'solar': 2, 'flachdach': 2, 'klempner': 6, 'karriere': 7, 'kontakt': 9}
HOCH_MQ = '(max-aspect-ratio: 2/3)'
def hochformat(t, name):
    import re, json
    hp = os.path.join(b.OUT, 'assets', 'js', 'hoch.json')
    box = json.load(open(hp)) if os.path.exists(hp) else {}
    def ersetze(m):
        tag = m.group(0); n = m.group(1)
        if n not in box or '<picture' in t[max(0, m.start() - 9):m.start()]: return tag
        cw = box[n][2]
        # volle Ausschnittbreite als 1x-Quelle: Stationen zoomen bis 1,3x, Retina braucht ~1000 px, die Datei hat ~1130
        return f'<picture><source media="{HOCH_MQ}" srcset="assets/img/{n}-hoch-{cw}.webp">{tag}</picture>'
    if name == 'index':
        return re.sub(r'<img[^>]*?src="assets/img/(h\d(?:-[a-z]+)?)-\d+\.webp"[^>]*>', ersetze, t)
    # Unterseiten: nur das Kopfbild
    m = re.search(r'<section class="u-hero"[^>]*>.*?</section>', t, flags=re.S)
    if not m: return t
    teil = re.sub(r'<img[^>]*?src="assets/img/([a-z0-9-]+?)-\d+\.webp"[^>]*>', ersetze, m.group(0), count=1)
    return t[:m.start()] + teil + t[m.end():]

def umbiegen():
    import re, glob
    for f in glob.glob(os.path.join(b.OUT, '*.html')):
        t = open(f).read(); name = os.path.splitext(os.path.basename(f))[0]
        t = re.sub(r'index\.html#k\d">← Zurück zur Dachlinie', f'index.html#hm-{ZURUECK.get(name, 1)}">← Zurück zum Sinkflug', t)
        t = t.replace('index.html#k1"><small>00</small>Die Dachlinie', 'index.html#hm-1"><small>00</small>Der Sinkflug')
        t = re.sub(r'index\.html#k8"', 'index.html#stimmen"', t)
        t = t.replace('Dachlinie', 'Sinkflug')
        # Unterseiten-Kopf: nur noch EIN Bild (kein Split), jedes Bild nur auf einer Seite
        t = re.sub(r'<div class="unten">.*?</div>(<div class="oben")', r'\1', t, count=1, flags=re.S)
        tausch = {'daemmung': ('a4', 'b4'), 'klempner': ('a7', 'b7'), 'flachdach': ('a6', 'u-flachdach')}.get(name)
        if tausch:
            if tausch[1] == 'u-flachdach':
                t = re.sub(r'<section class="u-block"><div class="bildreihe">.*?</div></section>', '', t, count=1, flags=re.S)
            t = t.replace(f'assets/img/{tausch[0]}-', f'assets/img/{tausch[1]}-')
        t = hochformat(t, name)
        open(f, 'w').write(t)

if __name__ == '__main__':
    b.main(); umbiegen()
