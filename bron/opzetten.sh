#!/usr/bin/env bash
# Zet een werkmap klaar waarin alle scripts draaien. Gebruik: bash opzetten.sh [werkmap]
# De scripts bevatten vaste paden van de computer waarop ze gemaakt zijn. Dit script kopieert ze en zet
# jouw werkmap erin; de bestanden in de repo blijven zoals ze zijn.
# zetonline.sh gaat bewust NIET mee: dat zou de nieuwere versie op branch `spel` overschrijven.
set -euo pipefail
BRON="$(cd "$(dirname "$0")" && pwd)"; DOEL="${1:-$HOME/wiebelbeestjes-bouw}"
case "$DOEL" in *" "*) echo "Kies een werkmap zonder spaties."; exit 1;; esac
[ -e "$DOEL" ] && { echo "$DOEL bestaat al. Kies een andere map, dan raakt er niets kwijt."; exit 1; }
for p in python3 node ffmpeg curl tar; do command -v $p >/dev/null || { echo "Installeer eerst: $p"; exit 1; }; done
mkdir -p "$DOEL"; DOEL="$(cd "$DOEL" && pwd)"; W="$DOEL/werk"; S="$DOEL/spel"
mkdir -p "$W/lied/dl" "$W/lied/m" "$W/kleur/fnt/package/files" "$S/online"
cp "$BRON"/lied-maken/* "$BRON"/aanvulling/*.* "$W/"; cp "$BRON"/lied-maken/* "$BRON"/aanvulling/*.json "$W/lied/"
rm -f "$W/zetonline.sh" "$W/lied/zetonline.sh"
cp "$BRON"/aanvulling/font/* "$W/kleur/fnt/package/files/"
cp "$BRON"/spel/* "$S/"; cp "$BRON"/spel/icoon-*.png "$S/online/"; cp "$BRON"/spel/{themalied,beestjesrap}.mp3 "$W/lied/"
python3 - "$W" "$S" <<'PY'
import sys,pathlib
w,s=sys.argv[1:]
for m in(w,w+'/lied'):
    for f in pathlib.Path(m).iterdir():
        if f.suffix in('.py','.js','.sh'):
            a=f.read_text(encoding='utf-8');b=a.replace('/tmp/claude-0/s/853247216744/scratchpad',w).replace('/home/user/wiebelbeestjes',s)
            if a!=b:f.write_text(b,encoding='utf-8')
PY
echo "Python-pakketten installeren"
python3 -m venv "$W/venv"; "$W/venv/bin/pip" install -q -r "$BRON/requirements.txt"
echo "Stemmen downloaden (4 keer 67 MB)"
U=https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models
cd "$W/lied/dl"
for v in nl_NL-pim-medium nl_NL-ronnie-medium nl_BE-nathalie-medium nl_BE-rdh-medium; do
  curl -fsSL --retry 3 -o s.tar.bz2 "$U/vits-piper-$v.tar.bz2"; tar xjf s.tar.bz2; rm s.tar.bz2
done
cd "$W/lied"; ../venv/bin/python duur2.py; ../venv/bin/python vast.py
echo "Klaar. Werkmap: $W   Spel: $S"
