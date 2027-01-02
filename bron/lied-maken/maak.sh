#!/bin/bash
# Alles bijwerken na een nieuw beestje in beestjes.js: rap, spelstem, teller, website. Kleurplaten maakt het spel zelf.
set -e; D=/tmp/claude-0/s/853247216744/scratchpad; cd $D/lied; export OMP_NUM_THREADS=1
node namen.js > namen.json
../venv/bin/python maaklied.py rap | tail -1; ../venv/bin/python spelstem.py | tail -1; ../venv/bin/python naarspel.py
cd $D; node controle.js; node zinnen.js
python3 een.py https://jordyvanlankveld.github.io/wiebelbeestjes; python3 app.py; bash tb2.sh; bash tb3.sh
