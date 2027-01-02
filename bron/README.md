# Bron van Wiebelbeestjes: stem, rap en bouwscripts

Hier staat alles waarmee de stem, de liedjes en `index.html` zijn gemaakt, in de stand van het spel op branch `spel`. Het bouwscript levert precies de `index.html` op die live staat, op het versienummer na.

> **Let op:** draai `lied-maken/zetonline.sh` niet. Dat vervangt de hele website in één keer.

## Wat staat waar

| Map | Inhoud |
|---|---|
| `lied-maken/` | De volledige map met scripts. Bevat vaste paden van de computer waarop ze zijn gemaakt. |
| `spel/` | De losse bronbestanden: `index.html`, `beestjes.js`, `tekenen.js`, `liedjes.js`, `stem.js`, `three.min.js`, het geluid en de plaatjes. |
| `aanvulling/` | Bestanden die de scripts nodig hebben maar die niet in `lied-maken/` zaten. |
| `opzetten.sh` | Maakt een werkmap, past de paden aan en haalt pakketten en stemmen op. |
| `requirements.txt` | De Python-pakketten met hun versie. |

Belangrijkste scripts in `lied-maken/`:

| Script | Doet |
|---|---|
| `namen.js` | Haalt namen, evoluties, aanvallen en uitroepen uit het spel (`namen.json`). |
| `tekst.py` | De songteksten, en in `N` de uitspraak van elk beestje. |
| `spelstem.py` | Spreekt alle zinnen in en maakt `stem.mp3` en `stem.js`. Uitspraak: `EV` (evoluties), `MV` (aanvallen), `RP` (uitroepen), `WD` (plaatsen en losse woorden), `SN` (spelersnamen). |
| `zang2.py` | Het stemmodel aansturen: duur per klank en, bij zingen, de toonhoogte. |
| `klank.py` | De instrumenten en de effecten. |
| `maaklied.py` | Maakt de rap en het themalied. |
| `naarspel.py` | Zet de tijden van de tekst in `liedjes.js` en kopieert de mp3's. |
| `duur2.py`, `vast.py` | Passen het stemmodel aan, zodat je de duur per klank kunt uitlezen en opgeven. |
| `een.py` | **Het bouwscript van `index.html`**: voegt alle losse bestanden samen in `spel/online/`, en in één los bestand. |
| `app.py` | Maakt er daarna een webapp van (manifest, offline, versienummer). |
| `p48.py` t/m `p67.py` | De stappen waarmee `index.html` en `beestjes.js` zijn gegroeid. Begint bij `v47.html`, `v49b.js` en `v54t.js`. |

## De stem

- **Programma:** [Piper](https://github.com/OHF-Voice/piper1-gpl), `piper-tts` 1.9.2. Alleen het omzetten van tekst naar klanken (espeak-ng, taal `nl`) komt daaruit; het model draait via `onnxruntime`.
- **Spelstem en rapper:** `nl_NL-pim-medium`, 22.050 Hz, één spreker, dataset CC0.
- **Koortje in de liedjes:** ook `nl_NL-ronnie-medium`, `nl_BE-nathalie-medium` en `nl_BE-rdh-medium` (alle drie CC0).
- **Downloadplek:** <https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models>, bestanden `vits-piper-<naam>.tar.bz2`, elk 67 MB.
- **Controle:** sha256 van het gedownloade `nl_NL-pim-medium.onnx` is `369448594e2e3ace75688aaa551a79ef6e09f5d0f0946d6b115cc6b8daf7a95d`.

Instellingen van de spelstem (`maak1` in `spelstem.py`):

| Instelling | Waarde |
|---|---|
| Tempo (`length_scale`) | 1,04 × 1,07 |
| Jonger en hoger (`R`) | 1,07: iets sneller afgespeeld, het tempo is daar vooraf op aangepast |
| Variatie in klank (`noise_scale`) | 0,55 |
| Variatie in duur (`noise_w`) | 0,35 |
| Nabewerking | lage tonen onder 110 Hz weg, gelijk volume, zachte begrenzing |
| Bestand | mp3, mono, 24 kHz, 56 kbit/s |

`stem.mp3` is één bestand met alle stukjes achter elkaar. `stem.js` zegt per stukje tekst waar het begint, hoeveel bytes het is en hoeveel seconden het duurt. Die twee horen dus altijd bij elkaar.

## Versies

Python 3.13.18, Node 22.24.0, ffmpeg 6.1.1 (met `libmp3lame`). De Python-pakketten staan in `requirements.txt`. Gemaakt op Linux; de stem, de rap en het bouwscript zijn ook op een Mac met Python 3.12 gedraaid. `snel.sh`, `tb*.sh` en `maak.sh` gebruiken `sed -i` zoals op Linux en hebben op een Mac `gnu-sed` nodig.

## Opnieuw maken

Eén keer klaarzetten (ongeveer 270 MB aan downloads, in een nieuwe map):

```bash
bash bron/opzetten.sh ~/wiebelbeestjes-bouw
cd ~/wiebelbeestjes-bouw/werk/lied
```

Alle commando's hieronder draai je in die map `werk/lied`.

**Stem en rap allebei:**

```bash
bash neemop.sh                       # rap.log en stem.log; klaar.txt zegt "uit 0" als het goed is
../venv/bin/python naarspel.py       # liedjes.js en mp3's naar ../../spel
```

**Alleen de stem** (schrijft `stem.mp3` en `stem.js` in `../../spel`):

```bash
node namen.js > namen.json
../venv/bin/python spelstem.py
```

**Alleen de rap, of het themalied:**

```bash
node namen.js > namen.json
../venv/bin/python maaklied.py rap      # of: maaklied.py thema
../venv/bin/python naarspel.py
```

**De website bouwen** (schrijft in `../../spel/online`):

```bash
cd .. && python3 een.py https://jordyvanlankveld.github.io/wiebelbeestjes && python3 app.py
```

De opname duurde op een computer met 4 kernen ongeveer 5 minuten. Er zit wat toeval in de stem, dus een nieuwe opname klinkt hetzelfde maar is niet byte voor byte gelijk.

## Een naam toevoegen of veranderen

1. Pas de naam aan in `spel/beestjes.js`.
2. Zet de uitspraak van een beestje in `N.update(...)` in `tekst.py`, die van een evolutie in `EV` en van een hoogste evolutie in `TP` in `spelstem.py`. Dat is klankschrift (IPA); `ˈ` staat vóór de klemtoon. Zonder regel in `EV` raadt espeak-ng de uitspraak.
3. Een nieuw beestje krijgt vanzelf een regel in de rap, maar die rijmt niet. Zet de naam daarom zelf in een rijmpaar in `VERS` in `tekst.py`. Staat een oude naam in `VERS`, verander hem daar ook. `python rijm.py` controleert of alles rijmt, past en precies één keer voorkomt.
4. Maak de stem en de rap opnieuw. Komt er alleen iets bij, dan is `python spelstem.py nieuw` genoeg: dat neemt alleen de ontbrekende stukjes op. Is een uitspraak veranderd, draai dan `python spelstem.py` zonder `nieuw`.

## Wat ontbreekt

- **Stappen van vóór `p41.py`.** `p41.py` t/m `p47.py` en hun beginbestanden (`v40*`, `v45`, `v46` in `aanvulling/`) zitten er ter informatie bij. Oudere stappen niet. Voor het bouwen is dit allemaal niet nodig: dat begint bij `p48.py`.
- **Hulpmiddelen om te testen.** De luistertest (`keur.py`, `keurstem.py`, `hoor.py`) heeft daarnaast `sherpa-onnx` 2.0.4 nodig en het model [sherpa-onnx-whisper-small](https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models). De `.js`-tests hebben Playwright met Chromium nodig.
- **Bewust weggelaten:** de stemmodellen, de Python-omgeving, tussenopnames (`.wav`) en `Wiebelbeestjes.html` (die maakt `een.py` zelf).

## Rechten

`three.min.js` valt onder de MIT-licentie, het lettertype Grandstander onder de SIL Open Font License (zie `aanvulling/font/LICENSE`).
