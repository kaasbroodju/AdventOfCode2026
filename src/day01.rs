//! # Dag 1: Dusty Shed
//!
//! Ook te lezen in `docs/day01/README.md`.
//!
//! **Kernconcepten:** counting array, byte-parsing, binary search (gesorteerd invoegen)
//!
//! ## Het probleem
//! De input is een lijst ID's, één per regel, en veel ID's komen meerdere keren voor. Part 1 vraagt
//! naar de drie ID's die het vaakst voorkomen, part 2 naar de drie die het minst vaak voorkomen. De
//! naïeve aanpak is elk ID opzoeken in een hashmap, daarna de hele lijst sorteren en de uiteinden
//! pakken.
//!
//! ## Mijn stappen
//!
//! ### 1. Getallen lezen op byte-niveau
//! `parse_input` leest de input byte voor byte in plaats van met een standaard string-naar-getal
//! functie. In de ASCII-tabel zijn de cijfers `'0'` t/m `'9'` de waarden `0x30` t/m `0x39`, dus met
//! `byte & 0x0F` houd je precies het cijfer over. Per cijfer doe je `getal * 10 + cijfer`. Dat is
//! ongeveer 3,5× sneller dan de standaard string-naar-getal functie. Een variant die uitgaat van precies 3 cijfers per regel was
//! nog ~0,6 µs sneller, maar werkt niet op het voorbeeld uit de puzzeltekst (2 cijfers). Dat
//! verschil vond ik de generieke oplossing waard.
//!
//! ### 2. Tellen in een vaste array
//! De voor de hand liggende aanpak is een hashmap van ID naar telling. Omdat alle ID's onder de
//! 1000 liggen, gebruik ik in plaats daarvan een vaste array van 1000 vakjes: elk ID ís zijn eigen
//! index. Tellen is dan één keer door de input, zonder hashen en zonder geheugen aan te vragen
//! tijdens het tellen.
//!
//! ### 3. Gesorteerd invoegen met binary search
//! `build_sorted_list` loopt de telling-array af en zet elk ID dat minstens één keer voorkomt op de
//! juiste plek in een lijst die gesorteerd is op telling. `recursive_binary_search` vindt die plek:
//! steeds het midden bekijken en de helft wegstrepen kost ongeveer 10 stappen bij 1000 elementen, in
//! plaats van tot 1000 stappen als je de lijst van voor naar achter doorloopt. Part 1 pakt de drie
//! achteraan, part 2 de drie vooraan.
//!
//! ### 4. Wat ik bewust niet heb gedaan
//! Je kunt ook alleen de top 3 en de bodem 3 bijhouden. Ik kies voor een volledig gesorteerde lijst:
//! dan werkt de oplossing nog als de vraag verandert naar "de top 5" of "de mediaan". Ik heb ook een
//! ring buffer (deque) overwogen, die bij invoegen alleen de kortste kant opschuift. Gemeten was de
//! gewone groeiende array zo'n 12% sneller: bij hooguit 1000 ID's is opschuiven goedkoop, en de extra
//! rekenstap die een ring buffer bij elke lookup in de binary search doet (de positie omrekenen rond
//! het einde van de buffer), kost meer dan het oplevert.
//!
//! ## Timing (`cargo bench`, mediaan)
//! Parse: 6,0 µs · Part 1: 9,2 µs · Part 2: 9,2 µs
//!
//! *Zelf vast? Gebruik `/student-stuck` of `/student-deep-dive` in Claude Code.*

use crate::Day;

pub struct Day01;

const INPUT_SIZE: usize = 1000;
pub type IdCounts = [usize; INPUT_SIZE];

impl Day<IdCounts, usize> for Day01 {
    fn parse_input(&self, input: &str) -> IdCounts {
        // Elk ID is direct zijn eigen index: ids[123] is hoe vaak ID 123 voorkomt.
        let mut ids = [0usize; INPUT_SIZE];
        let mut id = 0;
        let mut in_number = false;
        // Op byte-niveau i.p.v. lines() + parse(): geen strings, geen foutcontroles per regel.
        for &byte in input.as_bytes() {
            if byte.is_ascii_digit() {
                // ASCII '0'..'9' is 0x30..0x39: de onderste 4 bits zijn het cijfer zelf.
                id = id * 10 + (byte & 0x0F) as usize;
                in_number = true;
            } else if in_number {
                // Eerste niet-cijfer na een getal (\r of \n): het getal is af.
                ids[id] += 1;
                id = 0;
                in_number = false;
            }
        }
        // De laatste regel heeft niet altijd een newline erachter.
        if in_number {
            ids[id] += 1;
        }

        ids
    }

    fn part1(&self, input: &IdCounts) -> usize {
        let sorted_list = build_sorted_list(input);

        // Oplopend gesorteerd op telling, dus de vaakst voorkomende ID's staan achteraan.
        let n = sorted_list.len();
        sorted_list[n - 3] * sorted_list[n - 2] * sorted_list[n - 1]
    }

    fn part2(&self, input: &IdCounts) -> usize {
        let sorted_list = build_sorted_list(input);

        // En de minst voorkomende vooraan.
        sorted_list[0] * sorted_list[1] * sorted_list[2]
    }
}

fn build_sorted_list(input: &IdCounts) -> Vec<usize> {
    let mut sorted_list: Vec<usize> = Vec::with_capacity(INPUT_SIZE);

    for id in 0..INPUT_SIZE {
        let counter_value = input[id];
        // Telling 0 betekent: dit ID zat niet in de input.
        if counter_value == 0 {
            continue;
        }

        // Binary search vindt de plek in ~10 stappen; insert schuift de rest één plek op.
        // Een VecDeque schuift minder, maar was in criterion ~12% trager (zie //! bovenaan).
        match binary_search(&sorted_list, input, counter_value) {
            Some(pos_in_sorted) => {
                sorted_list.insert(pos_in_sorted, id);
            }
            None => {
                sorted_list.push(id);
            }
        }
    }

    sorted_list
}

fn binary_search(sorted_list: &Vec<usize>, input: &IdCounts, value: usize) -> Option<usize> {
    let ceil = sorted_list.len();
    if ceil == 0 {
        return None;
    } else {
        return Some(recursive_binary_search(sorted_list, input, value, 0, ceil));
    }
}

fn recursive_binary_search(
    sorted_list: &Vec<usize>,
    input: &IdCounts,
    value: usize,
    floor: usize,
    ceil: usize,
) -> usize {
    // Zoekgebied is leeg: hier hoort de nieuwe waarde.
    if floor == ceil {
        return floor;
    }

    // Kijk in het midden en streep de helft weg waar de waarde niet kan staan.
    let pointer = (floor + ceil) / 2;
    let p_id = sorted_list[pointer];
    let p_value = input[p_id];

    // `<` en niet `<=`: bij een gelijke telling zoeken we rechts verder. Zo komt een nieuw ID
    // achter ID's met dezelfde telling en blijven die op volgorde van ID (een stabiele sortering).
    return if value < p_value {
        recursive_binary_search(sorted_list, input, value, floor, pointer)
    } else {
        recursive_binary_search(sorted_list, input, value, pointer + 1, ceil)
    };
}
