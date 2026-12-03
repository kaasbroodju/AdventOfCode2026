# Advent of Code 2026 🎄⚡

Mijn oplossingen voor [Advent of Code 2026](https://adventofcode.com/2026), geschreven in Rust.

> ⚠️ **Spoilerwaarschuwing:** deze repository bevat complete oplossingen. Ben je zelf nog bezig met
> een dag? Kijk dan nog niet in `src/`, of gebruik de [student-skills](#leren-van-deze-repo-met-claude-code)
> hieronder om alleen zoveel te zien als je wilt.

## Over mij

Ik ben docent bij **Open-ICT** (Hogeschool Utrecht) en gildemeester van het **Back-end gilde**. Ik
doe mee aan Advent of Code om dezelfde reden als waarom ik het jullie aanraad: puzzelen met
algoritmes en datastructuren is de beste manier om er gevoel voor te krijgen. Deze repo is er om van
te leren, niet om van over te schrijven.

## De uitdaging: zo snel mogelijk

Een werkend antwoord is voor mij niet genoeg. **Ik daag mezelf uit om elke oplossing zo snel
mogelijk te laten draaien.** Dat betekent nadenken over:

- **Tijdcomplexiteit:** gaat mijn oplossing één keer door de input, of duizend keer?
- **Datastructuren:** is een array, hashmap, heap of iets anders hier het snelst?
- **Geheugen:** kan ik allocaties vermijden en data dicht bij elkaar houden (cache)?
- **Meten in plaats van gokken:** elke part wordt getimed, altijd in een release build.

Het mooie: in bijna elke puzzel zit een naïeve oplossing en een slimme. Het verschil daartussen is
precies wat je als back-end developer later nodig hebt als je systeem moet schalen.

## Resultaten

Gemeten met `cargo bench` ([criterion](https://github.com/bheisler/criterion.rs)) op mijn laptop:
de mediaan over duizenden runs. *Parse* is het omzetten van de tekst naar een datastructuur (het
bestand inlezen telt niet mee); *Part 1* en *Part 2* zijn het oplossen zelf, met die structuur als
startpunt. Klik op een dag voor de uitleg bovenaan de code.

| Dag | Parse | Part 1 | Part 2 |
|---|---|---|---|
| [01](src/day01.rs) | 6,0 µs | 9,2 µs | 9,2 µs |
| [02](src/day02.rs) | 68 ns | 6,3 µs | 4,1 µs |

## Zelf draaien

Je hebt [Rust](https://www.rust-lang.org/tools/install) nodig.

```sh
# Draai de standaarddag (ingesteld in src/main.rs)
cargo run --release

# Draai een specifieke dag
cargo run --release -- 1

# Benchmark een dag met criterion (duizenden runs, met statistiek)
cargo bench --bench day01
```

`cargo run` meet elke part één keer, met een koude cache. Dat geeft een indruk, maar is niet
betrouwbaar genoeg om twee varianten te vergelijken. Daarvoor gebruik ik
[criterion](https://github.com/bheisler/criterion.rs); de rapporten komen in `target/criterion/`.

Je eigen puzzelinput zet je in `inputs/dayXX` (bijvoorbeeld `inputs/day01`). Die bestanden staan
bewust **niet** in git: Advent of Code vraagt om inputs niet te delen. Gebruik altijd
`--release`: een debug build is in Rust vaak 10 tot 100 keer zo traag en zegt niets over de echte
snelheid.

### Hoe de code in elkaar zit

Elke dag implementeert de `Day`-trait uit [src/main.rs](src/main.rs):

- `parse_input`: zet de tekstinput om naar een handige datastructuur;
- `part1` en `part2`: lossen de twee delen op met die datastructuur;
- `solve`: leest het bestand, parset het en timet beide parts.

Door parsen los te trekken van oplossen meet ik alleen het algoritme, en kunnen part 1 en part 2
dezelfde geparste data hergebruiken.

## Leren van deze repo met Claude Code

In [.claude/skills/](.claude/skills/) staan skills voor [Claude Code](https://claude.com/claude-code).
Clone de repo, open Claude Code in deze map, en typ een van onderstaande commando's.

| Commando | Gebruik het als... |
|---|---|
| `/student-stuck` | ...je vastzit. Claude vraagt eerst door wat je al geprobeerd hebt en geeft daarna **maximaal één hint**. |
| `/student-explain` | ...je wilt weten waar het misgaat in **jouw eigen** aanpak of code. Claude wijst de fout aan, de fix schrijf je zelf. |
| `/student-explain-without-hints` | ...je wilt weten hoe **ik** het heb aangepakt, zonder het antwoord te krijgen. |
| `/student-deep-dive` | ...je een concept uit mijn oplossing echt wilt snappen: wat het is, hoe het werkt en waarom ik het gebruik. |

Geen van deze skills geeft je het antwoord dat je op adventofcode.com invult, en geen enkele schrijft
je oplossing voor je. Dat is bewust.

> `/teacher-document` is voor mij: daarmee schrijf ik de uitleg bovenaan elke `src/dayXX.rs`.

### Over AI-gebruik (lees dit even)

Binnen Open-ICT is AI een **ruggensteuntje, geen voorloper**. Hoeveel AI-gebruik verstandig is,
hangt af van je leerjaar:

- **Jaar 1:** het liefst helemaal zonder AI programmeren. Zelf vastlopen en zelf de oplossing
  vinden is waar het leren zit (*desirable difficulty*). Ook als je via je vooropleiding al kunt
  programmeren. Gebruik de skills hierboven pas als je echt vastzit, en neem je vraag gerust mee
  naar een medestudent, je coach of het BE gilde.
- **Jaar 2:** gebruik AI om te ontdekken wat je nog niet wist (*unknown unknowns*), niet om het werk
  te doen.
- **Jaar 3 en 4:** AI mag het typewerk doen, zolang jij het denkwerk doet. Kun je de code die eruit
  komt niet zelf uitleggen en aanpassen, dan heb je het niet geleerd.

Wil je je AoC-werk gebruiken als bewijs voor een evaluatie? Leg dan vast welke hulp je hebt gehad,
en haal feedback op aan de feedbacktafel van het gilde.

Veel plezier en succes deze december! 🦀
