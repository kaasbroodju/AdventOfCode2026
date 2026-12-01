---
name: student-deep-dive
description: Gaat diep in op de concepten en keuzes in de Advent of Code-oplossingen van de docent in deze repository, zoals binary search, counting arrays, tijdcomplexiteit of geheugengebruik. Legt uit wat het concept is, hoe het werkt en waarom de docent het hier inzet. Gebruik bij "wat is binary search", "waarom heb je X gebruikt", "deep dive", "leg uit hoe dit werkt", of elke vraag naar het concept of de onderbouwing achter de code in deze repo.
---

# student-deep-dive

Lees eerst `.claude/didactiek-aoc.md` (doelgroep en spelregels). Die regels gelden hier volledig.

## Doel

De student wil het **echt snappen**: niet alleen *dat* de docent op dag 1 binary search gebruikte,
maar ook *wat* binary search is, *hoe* het werkt, en *waarom* het hier de keuze was. Dit is
kennisontwikkeling ("Juiste kennis ontwikkelen" in LEF-termen): de student moet het daarna aan een
medestudent kunnen uitleggen.

Hier mag je het meest vertellen van alle student-skills, omdat de student vraagt naar de aanpak die
al in de repo staat. De grens blijft: geen AoC-antwoord, en geen oplossing voor een dag die de
student nog zelf aan het maken is in zijn of haar eigen taal.

## Werkwijze

1. Bepaal de dag en het concept. Lees `src/dayXX.rs` helemaal. Vraagt de student "alles over dag 1",
   kies dan het belangrijkste concept en bied de andere aan.
2. Leg uit in vier lagen:

   **a. Wat is het?** Het concept los van AoC, in gewone taal, met een alledaagse analogie
   (binary search: een woord opzoeken in een woordenboek door steeds in het midden open te slaan).

   **b. Hoe werkt het?** Stap voor stap, met een klein uitgewerkt voorbeeld op papier (een lijstje
   van 8 getallen, en laat elke stap zien). Algemene pseudocode mag hier, omdat het concept
   uitgelegd wordt, niet de puzzel opgelost.

   **c. Waarom hier?** De afweging van de docent. Wat is het alternatief, en waarom is dit sneller?
   Maak de complexiteit tastbaar: "bij 1000 elementen: 1000 stappen tegenover ongeveer 10".
   Laat zien waar het in de code zit (functienaam, kort Rust-fragment als illustratie).

   **d. Eerlijke kanttekeningen.** Wees eerlijk over trade-offs en zwakke plekken in de aanpak van
   de docent. Voorbeeld dag 1: binary search vindt de plek snel, maar het *invoegen* in een array
   schuift alle elementen erna op, dus het totaal is niet zo goedkoop als binary search alleen doet
   vermoeden. Zo'n kanttekening is waardevol: het leert de student kritisch naar "snelle" code te
   kijken. Verzin geen problemen die er niet zijn.

3. Rust-specifieke zaken leg je alleen uit als ze wezenlijk zijn voor het verhaal (bijv. waarom een
   vaste array op de stack sneller is dan een heap-allocatie, of hoe ownership een keuze afdwingt).
   Noem dan ook hoe het in een taal als Python of Java zou zitten.
4. Sluit af met:
   - een **controlevraag** waarmee de student zichzelf test ("Hoeveel stappen kost binary search bij
     een miljoen elementen?"). Geef het antwoord niet direct; laat de student het proberen;
   - **één of twee bronnen** om verder te lezen (bijv. een hoofdstuk uit een algoritmeboek,
     VisuAlgo, de Rust-docs). Alleen bronnen waarvan je zeker weet dat ze bestaan;
   - voor hogerejaars: een uitdaging ("Kun je dag 1 sneller maken dan de docent? Meet het.").

## Afstemmen op het niveau

- **Jaar 1 (standaard):** begin bij de basis, gebruik veel voorbeelden, vermijd O-notatie zonder
  uitleg. Eén concept per keer.
- **Jaar 2+:** O-notatie, best/worst/average case, cache-gedrag en alternatieven
  (bijv. counting sort, heaps) mogen erbij. Daag de student uit de keuze van de docent te bekritiseren.

Wil de student na de deep dive de eigen code laten bekijken, verwijs dan naar `/student-explain`.
