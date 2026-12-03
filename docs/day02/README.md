# Dag 2: Fulminating Farmland

De code: [src/day02.rs](../../src/day02.rs).

**Kernconcepten:** statemachine, branchless programming, modulair rekenen, bitmask als
verzameling, gesloten formule i.p.v. simulatie

## Het probleem
Een robot loopt langs een eindeloze rij van zes kleuren die zich steeds herhaalt, en springt per
instructie naar de eerstvolgende plek met die kleur. Part 1 vraagt hoe ver hij in totaal loopt.
Part 2 vraagt hetzelfde, maar nadat je de instructies zo herschikt dat elke stap zo ver mogelijk
is. De naïeve aanpak loopt de rij echt af, en zoekt in part 2 bij elke stap opnieuw de beste
overgebleven instructie.

![De vraag: een robot op een eindeloze rij roygbv springt per instructie naar de eerstvolgende plek met die kleur; part 1 volgt de volgorde, part 2 herschikt voor de grootste stappen](01-vraag.png)

## Mijn stappen

![Overzicht: de input gaat naar part 1 (statemachine met step, teller als antwoord) en naar part 2 (een byte met kleuren, trailing zeros, formule)](02-overzicht.png)

### 1. Kleuren op een cirkel
Omdat het patroon zich herhaalt, is de rij eigenlijk een cirkel van zes plekken. `color_index`
geeft elke kleur een index 0 t/m 5; meer hoef je over de rij niet te onthouden.

![De zes kleuren op een cirkel met index 0 tot 5, en de tabel van color_index inclusief een fout bij een onbekende letter](03-cirkel.png)

### 2. Afstand zonder lopen en zonder `if`
`step` rekent de afstand vooruit uit met één modulo-formule (`%`, de rest na delen door 6), in
plaats van plek voor plek verder te tellen. De formule geeft 1 t/m 6 en nooit 0, dus "dezelfde
kleur = volle ronde" heeft geen aparte `if` nodig. Dat is branchless programming: bij elke `if`
gokt de processor alvast welke kant hij op gaat, en bij onvoorspelbare input gokt hij vaak fout.

![De formule van step met de volledige 6 bij 6 tabel van afstanden en twee uitgewerkte voorbeelden](04-step.png)

### 3. Part 1 als statemachine in één getal
De toestand is de kleur waar de robot staat plus de afstand tot nu toe; elke instructie is één
overgang. Kleur (3 bits) en teller (13 bits) zitten samen in één 16-bit getal (bit-packing), zodat
de hele statemachine in één register past. `part1` gaat zo één keer door de input.

![De indeling van het 16-bit getal: 3 bits kleur en 13 bits teller, met STATE_MASK, COUNTER_MASK en de startwaarde](05-toestand.png)

![Eén overgang bit voor bit: toestand uitpakken met maskers, step optellen, en weer inpakken](06-overgang.png)

![Part 1 doorgelopen op het voorbeeld gbrrv: per letter de step, de teller en de machine in bits](07-part1.png)

### 4. Part 2: niet herschikken, maar redeneren
Het herschikken nabootsen is niet nodig. De totale afstand is gewoon de plek waar de robot
eindigt, en elke stap is hooguit 6. Wat telt is dus op welke kleur hij in de laatste ronde
uitkomt: de kleinste niet-rode kleur in de input. Zo wordt part 2 een formule, geen simulatie.

![De gretige herschikking uitgeschreven op het voorbeeld gvrogv: eerst rood, dan de kleuren van hoog naar laag](08-gretig.png)

![Afleiding van de formule op een getallenlijn: de totale afstand is de eindpositie in de laatste ronde](09-formule.png)

### 5. Welke kleuren? Eén byte
`part2` verzamelt de kleuren in één byte: bit *i* staat aan als kleur *i* voorkomt, dus geen
hashset en geen geheugen aanvragen. Het aantal *trailing zeros* (nullen vanaf rechts) geeft de
kleinste kleur; de meeste talen hebben daar een ingebouwde functie voor, en de processor doet het
in één instructie. Een extra "schildwacht"-bit vervangt de `if` voor als er geen niet-rode kleur is.

![De kleuren-byte: rood wegmaskeren, schildwacht op bit 6, trailing zeros vindt de kleinste kleur, en de formule ingevuld](10-bitmask.png)

## Timing (`cargo bench`, mediaan)
Parse: 68 ns · Part 1: 6,3 µs · Part 2: 4,1 µs

*Zelf vast? Gebruik `/student-stuck` of `/student-deep-dive` in Claude Code.*

## Zelf renderen

De plaatjes komen uit [scene.py](scene.py) ([Manim Community](https://www.manim.community/)).

```sh
uv tool install manim --python 3.12
manim -s -qm docs/day02/scene.py Frame01Vraag Frame02Overzicht Frame03Cirkel Frame04Step 
    Frame05Toestand Frame06Overgang Frame07Part1 Frame08Gretig Frame09Formule Frame10Bitmask
```

`-s` slaat alleen het laatste frame op als PNG; de plaatjes komen in `media/images/scene/`.
