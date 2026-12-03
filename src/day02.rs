//! # Dag 2: Fulminating Farmland
//!
//! Ook te lezen in `docs/day02/README.md`.
//!
//! **Kernconcepten:** statemachine, branchless programming, modulair rekenen, bitmask als
//! verzameling, gesloten formule i.p.v. simulatie
//!
//! ## Het probleem
//! Een robot loopt langs een eindeloze rij van zes kleuren die zich steeds herhaalt, en springt per
//! instructie naar de eerstvolgende plek met die kleur. Part 1 vraagt hoe ver hij in totaal loopt.
//! Part 2 vraagt hetzelfde, maar nadat je de instructies zo herschikt dat elke stap zo ver mogelijk
//! is. De naïeve aanpak loopt de rij echt af, en zoekt in part 2 bij elke stap opnieuw de beste
//! overgebleven instructie.
//!
//! ## Mijn stappen
//!
//! ### 1. Kleuren op een cirkel
//! Omdat het patroon zich herhaalt, is de rij eigenlijk een cirkel van zes plekken. `color_index`
//! geeft elke kleur een index 0 t/m 5; meer hoef je over de rij niet te onthouden.
//!
//! ### 2. Afstand zonder lopen en zonder `if`
//! `step` rekent de afstand vooruit uit met één modulo-formule (`%`, de rest na delen door 6), in
//! plaats van plek voor plek verder te tellen. De formule geeft 1 t/m 6 en nooit 0, dus "dezelfde
//! kleur = volle ronde" heeft geen aparte `if` nodig. Dat is branchless programming: bij elke `if`
//! gokt de processor alvast welke kant hij op gaat, en bij onvoorspelbare input gokt hij vaak fout.
//!
//! ### 3. Part 1 als statemachine in één getal
//! De toestand is de kleur waar de robot staat plus de afstand tot nu toe; elke instructie is één
//! overgang. Kleur (3 bits) en teller (13 bits) zitten samen in één 16-bit getal (bit-packing), zodat
//! de hele statemachine in één register past. `part1` gaat zo één keer door de input.
//!
//! ### 4. Part 2: niet herschikken, maar redeneren
//! Het herschikken nabootsen is niet nodig. De totale afstand is gewoon de plek waar de robot
//! eindigt, en elke stap is hooguit 6. Wat telt is dus op welke kleur hij in de laatste ronde
//! uitkomt: de kleinste niet-rode kleur in de input. Zo wordt part 2 een formule, geen simulatie.
//!
//! ### 5. Welke kleuren? Eén byte
//! `part2` verzamelt de kleuren in één byte: bit *i* staat aan als kleur *i* voorkomt, dus geen
//! hashset en geen geheugen aanvragen. Het aantal *trailing zeros* (nullen vanaf rechts) geeft de
//! kleinste kleur; de meeste talen hebben daar een ingebouwde functie voor, en de processor doet het
//! in één instructie. Een extra "schildwacht"-bit vervangt de `if` voor als er geen niet-rode kleur is.
//!
//! ## Timing (`cargo bench`, mediaan)
//! Parse: 68 ns · Part 1: 6,3 µs · Part 2: 4,1 µs
//!
//! *Zelf vast? Gebruik `/student-stuck` of `/student-deep-dive` in Claude Code.*

use crate::Day;

pub struct Day02;

// Bit-packing: de bovenste 3 bits van een u16 zijn de huidige kleur, de onderste 13 de teller.
const STATE_SHIFT: u16 = 13;
const STATE_MASK: u16 = 0b111 << STATE_SHIFT;
const COUNTER_MASK: u16 = (1 << STATE_SHIFT) - 1;

pub type Waypoints = String;

impl Day<Waypoints, usize> for Day02 {
    fn parse_input(&self, input: &str) -> Waypoints {
        input.to_owned()
    }

    fn part1(&self, input: &Waypoints) -> usize {
        let mut machine: u16 = (color_index(b'r') as u16) << STATE_SHIFT;

        // Eén overgang van de statemachine per instructie: toestand uitpakken, stappen optellen,
        // nieuwe kleur en teller weer samen terugschrijven. Geen enkele `if` in deze lus.
        for c in input.trim().bytes() {
            let target = color_index(c) as u16;
            let state = (machine & STATE_MASK) >> STATE_SHIFT;
            let counter = (machine & COUNTER_MASK) + step(state as usize, target as usize) as u16;
            debug_assert!(counter <= COUNTER_MASK, "counter past 13 bits");

            machine = (target << STATE_SHIFT) | counter;
        }

        (machine & COUNTER_MASK) as usize
    }

    fn part2(&self, waypoints: &Waypoints) -> usize {
        // Bitmask als verzameling: bit i staat aan als kleur i ergens voorkomt.
        let mut present: u8 = 0;
        for c in waypoints.trim().bytes() {
            present |= 1 << color_index(c);
        }

        // `& !1` haalt rood (bit 0) weg; bit 6 is een schildwacht, zodat er altijd een bit aan
        // staat (branchless: geen `if` voor "geen kleur gevonden"). trailing_zeros telt de nullen
        // vanaf rechts = de kleinste kleur-index die voorkomt.
        let smallest = ((present & !1) | 1 << CYCLE_LEN).trailing_zeros() as usize;

        CYCLE_LEN * waypoints.trim().len() - (CYCLE_LEN - smallest)
    }
    
    fn solve(&self, file_path: &str) {
        let input =
            std::fs::read_to_string(file_path).expect(&format!("Failed to read file: {}", file_path));
    
        let parsed = self.parse_input(&input);
    
        let timer = std::time::Instant::now();
        let result1 = self.part1(&parsed);
        println!("Part 1: {:?} (took {:?})", result1, timer.elapsed());
    
        let timer = std::time::Instant::now();
        let result2 = self.part2(&parsed);
        println!("Part 2: {:?} (took {:?})", result2, timer.elapsed());
    }
}

const CYCLE_LEN: usize = 6;

fn color_index(c: u8) -> usize {
    match c {
        b'r' => 0,
        b'o' => 1,
        b'y' => 2,
        b'g' => 3,
        b'b' => 4,
        b'v' => 5,
        _ => panic!("invalid char found: {:?}", c as char),
    }
}

// Branchless overgang: afstand vooruit op de cirkel. De `- 1` en `+ 1` schuiven het bereik van
// 0..5 naar 1..6, zodat "zelfde kleur = volle ronde" geen aparte `if from == to` nodig heeft.
fn step(from: usize, to: usize) -> usize {
    (to + CYCLE_LEN - 1 - from) % CYCLE_LEN + 1
}
