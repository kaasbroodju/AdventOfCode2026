---
name: teacher-document
description: Schrijft of werkt de `//!`-documentatie bij bovenaan een Advent of Code-oplossing (src/dayXX.rs) voor de casual lezer die door de repository scrolt, en werkt de timings-tabel in de README bij. Gebruik deze skill wanneer de docent vraagt om een dag te documenteren, uit te leggen voor de repo, "teacher-document", of na het afronden van een nieuwe dag de uitleg wil laten schrijven.
---

# teacher-document

Je schrijft namens de docent (Open-ICT, BE-gildemeester) de uitleg bij een opgeloste dag. De
gebruiker van deze skill is de **docent**; de lezer van wat je schrijft is iemand die **casual
door de repo scrolt**: vaak een eerstejaars student, soms een hogerejaars of een andere AoC-fan.

## Wat de lezer wil

De lezer opent `src/dayXX.rs` of klikt vanuit de README door. Die wil in een halve minuut snappen:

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
4. Schrijf of vervang het `//!`-blok bovenaan `src/dayXX.rs` (zie format). Bestaand `//!`-commentaar
   van de docent zelf: niet overschrijven zonder te vragen.
5. Zet **inline-commentaar** (`//`) tussen de code op de plekken waar een lezer zou struikelen
   (zie "Inline-commentaar" hieronder). Het `//!`-blok vertelt het verhaal; de inline-comments
   zijn de bordjes langs de weg die naar dat verhaal terugwijzen.
6. Werk de rij voor deze dag bij in de timings-tabel in `README.md` (link + tijden). Zet **geen
   concepten, algoritmen of aanpak in de README**: die is spoilervrij, omdat studenten hem lezen
   voordat ze zelf aan een dag beginnen. De uitleg hoort alleen in het `//!`-blok van `src/dayXX.rs`.
7. Draai `cargo build` om te checken dat het commentaar compileert.
8. Laat de docent kort zien wat je hebt geschreven. Als je in de code iets ziet wat de uitleg
   ondermijnt (bijv. een stap die O(n²) is terwijl de rest O(n) is), benoem dat eerlijk aan de
   docent in plaats van het weg te poetsen. De docent beslist wat erin komt.

## Format van het `//!`-blok

Nederlands, maximaal ~25 regels, taal-agnostisch waar het kan:

```rust
//! # Dag NN: <titel van de puzzel>
//!
//! **Kernconcepten:** <concept 1>, <concept 2>
//!
//! ## Aanpak
//! <2-4 zinnen: wat doet de oplossing op hoofdlijnen. Geen antwoord, geen inputdetails.>
//!
//! ## Waarom zo?
//! <De afweging. Wat zou de naïeve aanpak zijn, en waarom is deze sneller of slimmer?
//! Noem de complexiteit in woorden: "één keer door de input" i.p.v. alleen O(n).>
//!
//! ## Waar kijken
//! - [`functienaam`]: <wat die doet, één regel>
//!
//! ## Timing (`cargo bench`, mediaan)
//! Parse: <tijd> · Part 1: <tijd> · Part 2: <tijd>
//!
//! *Zelf vast? Gebruik `/student-stuck` of `/student-deep-dive` in Claude Code.*
```

Gebruik Rust-termen alleen als ze er echt toe doen, en leg ze dan in een bijzin uit
(bijv. "een vaste array op de stack, dus geen heap-allocatie").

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
- **Kort.** Eén of twee regels. Is er meer te vertellen, dan hoort het in het `//!`-blok.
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
