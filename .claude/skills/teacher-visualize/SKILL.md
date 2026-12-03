---
name: teacher-visualize
description: Maakt met Manim een complete reeks stilstaande frames (PNG, als slides) waarmee je het hele algoritme van een Advent of Code-dag uit deze repo begrijpt en kunt nabouwen, en zet ze in docs/dayXX/README.md onder de stap die ze illustreren. Gebruik deze skill wanneer de docent vraagt om frames, plaatjes, visualisaties, een Manim-uitleg of "teacher-visualize" bij een dag. Geen video, geen audio, geen text-to-speech.
---

# teacher-visualize

Je maakt namens de docent (Open-ICT, BE-gildemeester) een reeks stilstaande frames (slides) bij een
opgeloste dag. De lezer is dezelfde als bij `/teacher-document`: iemand die door de repo scrolt,
vaak een eerstejaars.

**Het doel: wie alleen de frames op volgorde bekijkt, begrijpt het hele algoritme en kan het
nabouwen**, zonder de code of de tekst te lezen. De frames zijn dus geen illustraties bij de tekst,
maar een complete uitleg in beeld. Toets dat aan het eind: kun je uit de frames alleen elke
functie van de oplossing opnieuw schrijven, inclusief de randgevallen?

## Harde grenzen

- **Alleen stills (PNG).** Geen video, geen GIF, geen audio, **nooit text-to-speech** of voiceover
  (dus ook geen `manim-voiceover`). Render altijd met `-s` (laatste frame opslaan).
- **Geen antwoorden en geen puzzelinput.** Inputs zijn gitignored volgens de AoC-regels. Gebruik
  een klein, zelfbedacht voorbeeld; neem ook geen voorbeelden of tekst letterlijk over uit de
  puzzeltekst.
- **Spoilervrij blijft spoilervrij.** Link `docs/dayXX/` niet vanuit de hoofd-README.
- **`src/dayXX.rs` blijft onaangeroerd**, ook het `//!`-blok. De tekst van de uitleg is van
  `/teacher-document` en staat identiek in het `//!`-blok en in `docs/dayXX/README.md`; jij voegt
  in die README alleen plaatjes en de sectie "Zelf renderen" toe, nooit tekst.

## Werkwijze

1. Bepaal de dag. Lees `src/dayXX.rs` helemaal en `docs/dayXX/README.md`. Bestaat die README nog
   niet, stel dan voor om eerst `/teacher-document` te draaien: de frames illustreren dat verhaal.
2. Bedenk **één klein, doorlopend voorbeeld** dat alle frames gebruiken (zelf verzonnen, niet uit de
   puzzeltekst). Kies het zo dat elk randgeval erin voorkomt (bijv. een gelijke telling, een lege
   lijst bij de eerste invoeging, een getal van meer cijfers). Reken het met de hand na tegen de
   code, zodat elk getal op elk frame klopt.
3. Plan de frames. Er is geen maximum: zoveel als nodig om alles te dekken, meestal 6 tot 10.
   Een complete reeks heeft, in deze volgorde:
   - **eerst de vraag** (frame 1): een recap van de puzzel in eigen woorden, op het zelfbedachte
     voorbeeld, inclusief wat part 1 en part 2 vragen. Nog géén oplossing, datastructuur of
     functienaam: de lezer moet eerst snappen wát er opgelost wordt. Neem de puzzeltekst niet
     over;
   - **een overzicht**: de pijplijn van input tot antwoord, met de functienamen en de
     datastructuur tussen elke stap;
   - **per datastructuur**: hoe hij eruitziet in het geheugen (vakjes, bits, indexen);
   - **per functie of lus**: de bewerking stap voor stap op het voorbeeld (een tabel van toestand
     per iteratie werkt goed), inclusief de exacte formule of conditie uit de code;
   - **de randgevallen**: wat er gebeurt bij leeg, gelijk, laatste regel zonder newline, enz.;
   - **het antwoord**: hoe de laatste stap het antwoord vormt, op het voorbeeld (een getal van het
     zelfbedachte voorbeeld mag, het echte AoC-antwoord nooit);
   - **een inzicht dat niet in de code staat** (bijv. waarom een formule klopt): een afleiding.
4. Schrijf `docs/dayXX/scene.py`: één `Scene`-klasse per frame (`Frame01Overzicht`, ...), op
   volgorde genummerd. Gedeelde kleuren en helpers bovenaan, zodat alle frames (en alle dagen) er
   hetzelfde uitzien.
5. Render naar de scratchpad, niet in de repo, en kopieer alleen de PNG's:
   ```sh
   manim -s -qm --media_dir <scratchpad>/manim docs/dayXX/scene.py Frame01Overzicht Frame02...
   ```
   De stills staan dan in `<scratchpad>/manim/images/scene/`. Kopieer ze als
   `docs/dayXX/01-<naam>.png`, `02-<naam>.png`, ... en verwijder oude PNG's die niet meer gebruikt
   worden.
6. **Bekijk elke PNG zelf** (Read-tool) voordat je verder gaat: overlappende tekst, tekst buiten
   beeld, onleesbaar kleine labels, kleuren die niet te onderscheiden zijn. Fix en render opnieuw.
7. Zet de plaatjes in `docs/dayXX/README.md` onder de stap waar ze bij horen, in volgorde:
   `![<beschrijvende alt-tekst>](01-<naam>.png)`. De vraag-frame komt onder de tekst van
   `## Het probleem`, het overzicht direct onder `## Mijn stappen`; een stap mag meerdere frames
   hebben. Geen extra bijschrift in de README.
   Vervang plaatjes die er al stonden in plaats van ze te dupliceren. Draai daarna
   `python .claude/skills/teacher-document/sync_doc.py XX --check`: dat moet "identiek" blijven.
8. Zet helemaal onderaan (na de timing-regel en de "Zelf vast?"-regel) een sectie
   `## Zelf renderen` met het installatie- en render-commando en een link naar `scene.py`.
9. Doe de nabouw-toets uit de inleiding en noem aan de docent wat eventueel nog alleen uit de code
   te halen is. Laat de frames zien (paden + bij welke stap elk frame staat).

## Stijl van de frames

- Manim Community (`from manim import *`), standaard donkere achtergrond.
- **Gebruik `Text`, geen `Tex`/`MathTex`**: geen LaTeX nodig, en een student kan de scene draaien
  met alleen `uv tool install manim`. Code en bits in een monospace font (`font="Consolas"`).
- **Elk frame staat op zichzelf** als slide: bovenaan `n/N · <titel>`, in het midden het beeld,
  onderaan één of twee zinnen die zeggen wat je ziet en waarom. Zet de exacte formule of conditie
  uit de code op het frame (in monospace) waar die het beeld verklaart.
- **Taal-agnostisch.** De lezer moet het algoritme in elke taal kunnen nabouwen. Schrijf
  pseudocode met C-achtige operatoren die bijna elke taal kent (`&`, `|`, `~`, `<<`, `>>`, `%`,
  `+=`) en algemene termen: "array van 1000 getallen", "lijst", "16-bit getal", "invoegen op
  plek 3", "achteraan toevoegen", "ring buffer (deque)", "trailing zeros", "fout: stop". Dus niet
  `Vec<usize>`, `u16`, `VecDeque`, `Option`/`None`, `push`, `insert(…)`, `to_owned()`, `!x`,
  `panic!` of `lines()`/`parse()`. Functienamen uit de oplossing mogen wel: dat zijn gewone namen.
  Ga alleen in op iets Rust-specifieks als het algoritme of de snelheid ervan afhangt, en leg het
  dan in een bijzin uit.
- Liever een frame extra dan een vol frame: past het niet leesbaar op 1280×720, splits het dan.
- Gebruik dezelfde termen en functienamen als de tekst in de README.
- Kleur heeft betekenis: gebruik dezelfde kleur voor hetzelfde ding in alle frames, en zorg dat
  verschil ook zonder kleur te zien is (label, positie of vorm).
- Labels in het Nederlands; Rust-namen (`step`, `trailing_zeros`) zoals ze in de code staan.

## Installatie (voor de docent of een student)

```sh
uv tool install manim --python 3.12
```

Recente Manim-versies brengen ffmpeg zelf mee (via PyAV). LaTeX is niet nodig zolang je `Text`
gebruikt.
