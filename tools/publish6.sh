#!/bin/zsh
# WETTERSEITE V6 Höhenmeter: neu/ als EIN Commit nach gh-pages + main von Engelstraenen/wetterseite-site (V2.77/V2.78, nie subtree split).
set -e
cd "$(dirname "$0")/.."
python3 tools/build6.py && python3 tools/dubletten6.py
touch neu/.nojekyll
git add -A neu tools konzepte verlauf CLAUDE.md && git commit -qm "${1:-WETTERSEITE aktualisiert}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
T=$(git rev-parse "HEAD:neu")
C=$(git commit-tree "$T" -m "WETTERSEITE Seite")
[ ${#C} -eq 40 ] || { echo "Commit-Hash ungültig: $C"; exit 1; }
git -c http.postBuffer=524288000 push -q -f site5 "${C}:refs/heads/gh-pages" "${C}:refs/heads/main"
echo "gh-pages = $C"
