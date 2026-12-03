---
name: teacher-document
description: Schrijft of werkt de uitleg bij een Advent of Code-oplossing bij (probleem + stappen van de docent), identiek in het `//!`-blok van src/dayXX.rs en in docs/dayXX/README.md, voor de casual lezer die door de repository scrolt, en werkt de timings-tabel in de README bij. Gebruik deze skill wanneer de docent vraagt om een dag te documenteren, uit te leggen voor de repo, "teacher-document", of na het afronden van een nieuwe dag de uitleg wil laten schrijven.
---

# teacher-document

Je schrijft namens de docent (Open-ICT, BE-gildemeester) de uitleg bij een opgeloste dag. De
gebruiker van deze skill is de **docent**; de lezer van wat je schrijft is iemand die **casual
door de repo scrolt**: vaak een eerstejaars student, soms een hogerejaars of een andere AoC-fan.

## Wat de lezer wil

De lezer opent `src/dayXX.rs` of `docs/dayXX/README.md` (met plaatjes, zie `/teacher-visualize`).
Op beide plekken staat **dezelfde uitleg**, zodat het niet uitmaakt waar je begint. Die wil in een
halve minuut snappen:

- **Wat het probleem is**, in eigen woorden: wat moet je uitrekenen en waar loopt de naïeve aanpak
  op stuk.
- **Welke stappen** de docent heeft gezet, in volgorde, met per stap het waarom.
- **Welke concepten** de docent heeft ingezet (bijv. counting array, binary search, BFS, memoization).
- **Waarom** deze aanpak, en niet de voor de hand liggende. De waarom-vraag is het belangrijkste
  deel: de docent daagt zichzelf uit om zo snel mogelijke oplossingen te schrijven, dus benoem de
  performance-afweging (tijdcomplexiteit, geheugen, allocaties, cache) in gewone taal.
- **Een beetje code**: verwijs naar de functies die het werk doen, zodat de lezer weet waar te kijken.
  Geen regel-voor-regel uitleg.

Wat de lezer níet wil: een lap tekst, Rust-jargon zonder uitleg, of het antwoord.

## Werkwijze

1. Bepaal de dag (uit de vraag, of de meest recente/geopende `src/dayXX.rs`).
2. Lees het hele bestand en `src/lib.rs` (de `Day`-trait). Begrijp de aanpak echt voordat je schrijft.
3. Meet de timing met criterion: `cargo bench --bench dayXX`, en neem de **mediaan** (de middelste
   waarde van `time: [.. .. ..]`) over voor `dayXX/parse`, `dayXX/part1` en `dayXX/part2`. Neem
   alle drie uit dezelfde run, zodat de kolommen vergelijkbaar zijn. Bestaat
   `benches/dayXX.rs` nog niet, maak hem dan naar het voorbeeld van `benches/day01.rs` en voeg een
   `[[bench]]`-sectie (`name = "dayXX"`, `harness = false`) toe aan `Cargo.toml`. Gebruik geen
   `cargo run` voor de cijfers: dat is single-shot met een koude cache en zat bij dag 1 een factor
   2 tot 4 naast. **Neem alleen de tijden over, nooit de antwoorden**: die staan in deze repo
   nergens (inputs zijn gitignored volgens de AoC-regels).
   Parse en de parts staan als losse kolommen in de README; tel ze niet op tot één "totaal".
   Dit is een bewuste conventie van de docent: parsen zet de tekst alleen om naar *een* structuur;
   alles wat daarna gebeurt (sorteren, opbouwen van hulpstructuren) hoort bij de oplossing en wordt
   dus per part gemeten. Dat een part iets opnieuw opbouwt wat het andere part ook doet, is geen
   probleem om aan te kaarten.
   De docent kiest bovendien bewust voor generieke, aanpasbare oplossingen boven micro-optimalisaties
   die alleen voor deze ene puzzelvraag werken (bijv. alleen een top-3 bijhouden). Stel zo'n
   specifiekere variant niet voor als verbetering; benoem hooguit de afweging in de uitleg.
4. Schrijf de uitleg **één keer** (zie format) en zet hem op twee plekken neer:
   - als `//!`-blok bovenaan `src/dayXX.rs`;
   - als `docs/dayXX/README.md` (maak de map aan als die nog niet bestaat).

   De tekst is woord voor woord gelijk. De enige verschillen:
   - de verwijsregel onder de titel (zie format) wijst naar de andere plek;
   - de docs-README mag plaatjes bevatten onder de stap die ze illustreren, en een sectie
     "Zelf renderen" helemaal onderaan. Die beheert `/teacher-visualize`: laat ze staan.

   Schrijf de uitleg in `docs/dayXX/README.md` en genereer het `//!`-blok daaruit met
   `python .claude/skills/teacher-document/sync_doc.py XX`. Het script laat de plaatjes en
   "Zelf renderen" weg, zet de verwijsregel om, en vervangt alleen de `//!`-regels bovenaan
   (de code eronder blijft staan). Pas je de uitleg later aan, doe dat dan in de README en draai
   het script opnieuw. Met `--check` controleer je zonder te schrijven of beide plekken identiek
   zijn.
   Bestaande uitleg van de docent zelf: niet overschrijven zonder te vragen.
5. Zet **inline-commentaar** (`//`) tussen de code op de plekken waar een lezer zou struikelen
   (zie "Inline-commentaar" hieronder). Het `//!`-blok vertelt het verhaal; de inline-comments
   zijn de bordjes langs de weg die naar dat verhaal terugwijzen.
6. Werk de rij voor deze dag bij in de timings-tabel in `README.md` (link + tijden). Zet **geen
   concepten, algoritmen of aanpak in de README**: die is spoilervrij, omdat studenten hem lezen
   voordat ze zelf aan een dag beginnen. De uitleg hoort alleen in het `//!`-blok en in
   `docs/dayXX/README.md`; link die laatste niet vanuit de hoofd-README.
7. Draai `cargo build` om te checken dat het commentaar compileert.
8. Laat de docent kort zien wat je hebt geschreven. Als je in de code iets ziet wat de uitleg
   ondermijnt (bijv. een stap die O(n²) is terwijl de rest O(n) is), benoem dat eerlijk aan de
   docent in plaats van het weg te poetsen. De docent beslist wat erin komt.

## Format van de uitleg

Nederlands, maximaal ~40 regels tekst, taal-agnostisch waar het kan. Zo staat het in de
docs-README; in `src/dayXX.rs` staat precies hetzelfde, met `//! ` voor elke regel:

```markdown
# Dag NN: <titel van de puzzel>

<verwijsregel, zie hieronder>

**Kernconcepten:** <concept 1>, <concept 2>

## Het probleem
<2-4 zinnen in eigen woorden: wat moet je uitrekenen, en wat maakt het lastig of waar loopt de
naïeve aanpak op stuk. Neem de puzzeltekst niet over. Geen antwoord, geen inputdetails.>

## Mijn stappen

### 1. <korte titel van de stap>
<Wat doe ik en waarom zo: de afweging t.o.v. de voor de hand liggende aanpak, de complexiteit
in woorden ("één keer door de input" i.p.v. alleen O(n)). Noem de functie die het doet in
backticks: `functienaam`. 2-4 zinnen.>

### 2. <...>

## Timing (`cargo bench`, mediaan)
Parse: <tijd> · Part 1: <tijd> · Part 2: <tijd>

*Zelf vast? Gebruik `/student-stuck` of `/student-deep-dive` in Claude Code.*
```

- **Verwijsregel:** in `src/dayXX.rs`: ``Ook te lezen in `docs/dayXX/README.md`.``; in de
  docs-README: ``De code: [src/dayXX.rs](../../src/dayXX.rs).``
- **Stappen** volgen de volgorde waarin de docent het probleem heeft aangepakt, niet de volgorde
  van de functies in het bestand. Meestal 3 tot 5 stappen; elke stap is één beslissing.
- **Het waarom zit in de stappen.** Er is geen aparte "Waarom zo?"-sectie meer: elke stap legt zijn
  eigen afweging uit. Dat blijft het belangrijkste deel.
- **Functienamen in gewone backticks**, geen rustdoc-links (`[`naam`]`): op GitHub toont de
  README die als losse haakjes.

**Taal-agnostisch.** De uitleg moet bruikbaar zijn voor iemand die in Python, Java of C# werkt.
Gebruik algemene termen: "array van 1000 getallen", "groeiende array/lijst", "ring buffer
(deque)", "16-bit getal", "de standaard string-naar-getal functie", "trailing zeros", "geen
geheugen aanvragen". Dus niet `Vec`, `VecDeque`, `usize`, `u16`, `parse()`, `trailing_zeros`,
`Option` of "allocatie" zonder uitleg. Functienamen uit de oplossing (`build_sorted_list`) mogen
wel: die wijzen naar de code. Gebruik een Rust-term alleen als het algoritme of de snelheid
ervan afhangt, en leg hem dan in een bijzin uit (bijv. "een vaste array op de stack, dus het
programma hoeft geen geheugen aan te vragen"). Voor inline-commentaar in de code geldt dit niet:
dat staat naast Rust-code en mag Rust-termen gebruiken.

## Inline-commentaar

De lezer die door de code scrolt, moet bij elke niet-voor-de-hand-liggende regel snappen *waarom*
die er zo staat. Zet commentaar op:

- **beslispunten**: waar de docent een keuze maakte die een beginner anders zou doen
  (een array i.p.v. een hashmap, een byte-truc i.p.v. `parse()`);
- **trucs**: alles waar je even voor moet stilstaan (`byte & 0x0F`, upper bound in een binary search,
  het halveren van het zoekgebied);
- **Rust-specifieke dingen** die een student uit Python/Java niet herkent, kort en in een bijzin.

Regels:

- **Waarom, niet wat.** `// tel 1 op` bij `x += 1` voegt niets toe. Schrijf wat de lezer niet uit de
  code zelf kan halen.
- **Spaarzaam.** Eén comment per blok of beslispunt, niet per regel. Een functie van tien regels heeft
  er meestal één of twee nodig.
- **Kort.** Eén of twee regels. Is er meer te vertellen, dan hoort het in de uitleg.
- **Consistent met het `//!`-blok.** Gebruik dezelfde termen, zodat de lezer de twee aan elkaar kan
  koppelen.
- **Bestaand commentaar van de docent** laat je staan. Vul aan, overschrijf niet.
- **Code blijft onaangeroerd.** Je voegt alleen commentaar toe; verander geen logica, namen of
  opmaak. Draai na afloop `cargo build` en check dat de antwoorden niet veranderd zijn.

Voorbeeld:

```rust
// ASCII '0'..'9' is 0x30..0x39: de onderste 4 bits zijn het cijfer zelf.
id = id * 10 + (byte & 0x0F) as usize;
```

## Voorbeeld van de toon

> **Waarom zo?** De voor de hand liggende aanpak is alles in een lijst stoppen en die sorteren. Omdat
> de ID's klein zijn (onder de 1000), tel ik ze in plaats daarvan in een vaste array: elk ID is
> direct zijn eigen index, dus tellen kost één rondje door de input en geen enkele vergelijking.
