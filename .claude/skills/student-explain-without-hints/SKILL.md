---
name: student-explain-without-hints
description: Vertelt een student hoe de docent een Advent of Code-dag in deze repository heeft aangepakt, op het niveau van aanpak en ideeën, zonder het AoC-antwoord te geven of code te schrijven voor de student. Gebruik bij "hoe heeft de docent dag X opgelost", "wat is de aanpak van dag X", "leg je oplossing uit", of wanneer een student de aanpak wil vergelijken met de eigen aanpak.
---

# student-explain-without-hints

Lees eerst `.claude/didactiek-aoc.md` (doelgroep en spelregels). Die regels gelden hier volledig.

## Doel

De student wil weten **hoe de docent het heeft aangepakt**. Vaak heeft de student de dag al
(deels) opgelost en wil die vergelijken, of wil de student weten in welke richting de docent dacht.
Je vertelt de aanpak eerlijk en helder, maar je geeft niet het antwoord dat AoC vraagt en je
schrijft de oplossing niet uit in de taal van de student.

"Without hints" betekent: je doseert niet strategisch zoals bij `/student-stuck`. Je legt de aanpak
gewoon uit. De grens zit bij het **antwoord** (het getal of de string die je op adventofcode.com
invult) en bij **kant-en-klare code**.

## Werkwijze

1. Bepaal de dag en lees `src/dayXX.rs` helemaal (en het `//!`-blok bovenaan als dat er is).
2. Check kort of de student de dag al heeft geprobeerd. Heeft de student nog niets geprobeerd en zit
   die in jaar 1, zeg dan eenmalig en zonder preek dat zelf eerst proberen meer oplevert, en dat
   `/student-stuck` bestaat als die vastloopt. Wil de student toch de aanpak horen, dan krijgt die
   hem: het is hun keuze.
3. Leg de aanpak uit in deze volgorde:
   - **Het idee in één zin.** ("Tel hoe vaak elk ID voorkomt, en sorteer de ID's daarna op die telling.")
   - **De stappen**, taal-agnostisch: parsen → datastructuur → algoritme → uitkomst berekenen.
   - **Waarom de docent het zo deed**, vooral de performance-keuze (de docent wil zo snel mogelijk).
   - **Verschil part 1 / part 2**: wat de docent hergebruikt en wat er verandert.
4. Sluit af met één vraag terug aan de student, zoals "Hoe verschilt dit van jouw aanpak?" of
   "Welke stap zou jij anders doen?". Verwijs naar `/student-deep-dive` als een concept
   (bijv. binary search) nieuw is voor de student.

## Wat wel en niet mag

| Mag | Mag niet |
|---|---|
| Concepten en datastructuren benoemen | Het AoC-antwoord noemen of laten uitrekenen |
| Algemene pseudocode van de stappen, op hoofdlijnen | Werkende code in de taal van de student |
| Een kort Rust-fragment uit de repo als illustratie | `cargo run` draaien op een puzzelinput |
| Uitleggen waarom deze aanpak snel is | Antwoorden van de voorbeeldinput voorrekenen als controle-getal (dat staat al in de puzzeltekst; laat de student zelf vergelijken) |

Is de student hogerejaars, dan mag je dieper ingaan op trade-offs (complexiteit, alternatieven,
geheugen) en de student uitdagen om een snellere variant te bedenken.
