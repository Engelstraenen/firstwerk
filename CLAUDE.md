# PROJEKT-MASTERFILE – FIRSTWERK (Seite heißt jetzt HÖHENMETER Bedachungen)
Gilt zusätzlich zur globalen Masterfile (~/.claude/CLAUDE.md).

## 1. Ziel und Endprodukt
Interaktive Demo-Webseite für einen erfundenen Dachdeckerbetrieb (FIRSTWERK Bedachungen, Annahme: Dortmund). Musterbeispiel für Akquise an Dachdecker (nach LICHTBOGEN Elektro, WARMHERZ, FARBKANTE Maler).
Probleme, die die Seite löst: Nachwuchs/Fachkräfte (Recruiting-Kapitel Film + 60-s-Bewerbung), Sturmschaden-Anfragenflut (Melder mit Foto/Adresse/Rückruf), unnötige Besichtigungen (Dach-Check per Foto/Drohne), Kunde kann sich das neue Dach nicht vorstellen (Material-Konfigurator), Preisdruck (Ablauf und Qualität sichtbar, Bewertungen), Winterloch (Wartung/Dach-Check jährlich), Solar aus einer Hand.

## 2. Qualitätsanspruch & Referenzen
- Aufbau wie FLUTLICHT27 (Film-Kapitel ↔ Motion Design), Niveau wie FARBKANTE (live engelstraenen.github.io/farbkante/).
- Leitmotiv eindeutig Dachdecker: Gerüst mit Absturzsicherung, Kran mit Ziegelpalette, Lattung, Eindecken Reihe für Reihe, Schieferhammer, Notsicherung mit Plane, Drohnen-Dachcheck.

## 3. Regeln für dieses Projekt
- Alle globalen Handwerks-Demo-Regeln (Vorher → Arbeit → Ergebnis, Kinetik-Typo, nie Platzhalter), mobil in 4 Größen prüfen.
- Keine echten Firmen, keine Preise/Euro, kein Wort „KI“, keine Rechtsaussagen. Bewertungen nur als „Beispiel“ markiert.
- Bilder für die Seite 4K, Storyboards 2K. sjinn Unlimited.

## 4. Skills, Plugins, Agenten, MCP
Keine zusätzlichen nötig.

## 5. Zugänge
gh (Engelstraenen), sjinn in Chrome eingeloggt.

## 6. Workflow & Freigabepunkte
3 Storyboards (Eugen wählt/mischt) → First Frames 4K → Video-Drafts gratis → Seite bauen → Storyboard-Abgleich → GitHub Pages.

## 7. Befehle
- Vorschau: `python3 -m http.server 4392 --directory site --bind 127.0.0.1` (Port 4392)
- Bilder: `python3 tools/assets.py` (assets-roh/4k -> site/assets/img)
- Prüfen: `python3 tools/check.py <url> <ordner>`
- sjinn-Warteschlange: tools/sjinn_fw.js in den sjinn-Tab einspielen, `FWQ.go()`. Einspielen ohne Abtippen: im Tab ein `<input type=file id=fwjs aria-label="FW script loader">` anlegen, Datei per Chrome-`file_upload` hineinladen, dann `(0,eval)(await fwjs.files[0].text())` (getestet 24.11.2026). Edits mit Referenz: Bild per `file_upload` in den Asset-Dialog laden (neuestes steht vorn, per Dateigröße prüfen), dann `FWQ.addRef('<ID>', '<url>')`.

## 7b. Live
- HÖHENMETER (seit 08.12.2026): Repo https://github.com/Engelstraenen/hoehenmeter-site · Pages https://engelstraenen.github.io/hoehenmeter-site/ (Technik) + /minimal/ (ruhig) · Remote site6. Alte Adresse wetterseite-site bleibt mit altem Stand stehen.
- ZWEI FASSUNGEN (seit 08.12.2026): Bauen tools/build7.py (Technik neu/ + Minimal neu/minimal/, Stil min.css), Name über `NEU` in build7.py. Veröffentlichen tools/publish6.sh (vorher git fetch site5!). Dubletten: tools/dubletten6.py [minimal].
- V6 Höhenmeter (seit 01.12.2026): Bauen tools/build6.py (nutzt build5 für Unterseiten), Bilder tools/assets6.py (assets-roh/v6/HM-*), Prüfen tools/check6.py + tools/dubletten6.py, Abnahme tools/abnahme6.py → Artifact PWLyB13V7ADYvEFkGmeK5W, Veröffentlichen tools/publish6.sh, sjinn-Warteschlange tools/sjinn_hm.js (GPT Image 2, 4K, max. 2 Plätze), Filme: Prompts konzepte/v6/video-prompts-hm.md, Quellen assets-roh/video/v6/<n>-720.mp4 (Dreamina Seedance 2.0 Mini Unlimited), Kette tools/film6.sh <n> <hochkant-x> (4K Real-ESRGAN → web_video scroll), Test tools/filmtest6.py (WebKit iPhone, braucht Range-Server: npx http-server neu -p 4397, Python http.server kann kein Range). Hochkant-Mitte h1 0,33 · h3 0,58 · h5 0,6 · h7 0,74 · h8 0,6.
- WETTERSEITE (seit 27.11.2026): Repo https://github.com/Engelstraenen/wetterseite-site · Pages https://engelstraenen.github.io/wetterseite-site/ · Abnahme https://claude.ai/artifact/PWLyB13V7ADYvEFkGmeK5W · Veröffentlichen: tools/publish5.sh (commit-tree, nie subtree split) · Bauen: tools/build5.py, Bilder tools/assets5.py, Prüfen tools/check5.py, Abnahme tools/abnahme5.py, Filme tools/upscale4k.sh + tools/vid4k.sh
- Alt (FIRSTWERK, Runde 1/2):
- GitHub: github.com/Engelstraenen/firstwerk (öffentlich) · Pages: https://engelstraenen.github.io/firstwerk/ (Branch gh-pages per `git subtree split --prefix site -b gh-pages` + `git push -f origin gh-pages`)

## 8. Offene Fragen
- keine (Runde-3-Konzepte OA-1/2/3 und alte FWV-Videos sind durch WETTERSEITE erledigt).

## 9. Entschieden
- 08.12.2026: Technik-Fassung von Eugen abgenommen („sieht echt cool aus“), Zusatzfilme h2/h6/h9 entfallen. Minimal-Fassung gebaut. Name: Eugen wählte HÖHENMETER Bedachungen (Slogan im Fuß: „Von 300 Metern bis auf Ihren First …“), neues Repo hoehenmeter-site.
- 01.12.2026: Eugen: „Die Seite ist Katastrophe mit diesem Split … Höhenmeter sollte es werden.“ → WETTERSEITE V6 = Storyboard OA-1a „Höhenmeter“ (Sinkflug 300 m → 0 m, Höhenmesser als Navigation), Farbwelt Schiefer-Anthrazit #101418 + Kupfer #c8814f für die ganze Seite, Unterseiten ohne Split. Name bleibt WETTERSEITE.
- 27.11.2026: Neubau V4: Eugen wählte Storyboard 2 „Die Dachlinie“ (Petrol #0f2b2f + Koralle #ff7a5c). Name WETTERSEITE Bedachungen (Eugen: nie wieder „-WERK“, FIRSTWERK klingt schlecht). Neue Seite in neu/ (tools/build5.py), Repo/Pages: wetterseite-site. Vorschau Port 4396.
- 23.11.2026: Name FIRSTWERK, Stadt Dortmund (Annahme).
- 23.11.2026: Storyboard 1 zu normal, 4 Helmkamera abgelehnt. Eugen will Vorschau-Seiten zu 2 Sturmnacht und 3 Von oben. Bilder gratis (975 Credits abgelehnt).

## 10. Ablage
Code: Dropbox/CLAUDE/Projekte/FIRSTWERK · Storyboards: konzepte/
