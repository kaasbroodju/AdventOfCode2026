# Dag 1: Dusty Shed

De code: [src/day01.rs](../../src/day01.rs).

**Kernconcepten:** counting array, byte-parsing, binary search (gesorteerd invoegen)

## Het probleem
De input is een lijst ID's, één per regel, en veel ID's komen meerdere keren voor. Part 1 vraagt
naar de drie ID's die het vaakst voorkomen, part 2 naar de drie die het minst vaak voorkomen. De
naïeve aanpak is elk ID opzoeken in een hashmap, daarna de hele lijst sorteren en de uiteinden
pakken.

![De vraag: een zelfbedacht lijstje ID's, part 1 vermenigvuldigt de drie vaakste, part 2 de drie minst voorkomende](01-vraag.png)

## Mijn stappen

![Overzicht: input, parse_input naar een telling-array, build_sorted_list naar een gesorteerde lijst, en part1/part2 die een uiteinde pakken](02-overzicht.png)

### 1. Getallen lezen op byte-niveau
`parse_input` leest de input byte voor byte in plaats van met een standaard string-naar-getal
functie. In de ASCII-tabel zijn de cijfers `'0'` t/m `'9'` de waarden `0x30` t/m `0x39`, dus met
`byte & 0x0F` houd je precies het cijfer over. Per cijfer doe je `getal * 10 + cijfer`. Dat is
ongeveer 3,5× sneller dan de standaard string-naar-getal functie. Een variant die uitgaat van precies 3 cijfers per regel was
nog ~0,6 µs sneller, maar werkt niet op het voorbeeld uit de puzzeltekst (2 cijfers). Dat
verschil vond ik de generieke oplossing waard.

![Het ASCII-cijfer '7' als bits, AND met 0x0F, en hoe 427 cijfer voor cijfer wordt opgebouwd](03-bytes.png)

![De vier regels van de parse-lus en een tabel van id en in_number per byte voor de input 42, newline, 7](04-parse-lus.png)

### 2. Tellen in een vaste array
De voor de hand liggende aanpak is een hashmap van ID naar telling. Omdat alle ID's onder de
1000 liggen, gebruik ik in plaats daarvan een vaste array van 1000 vakjes: elk ID ís zijn eigen
index. Tellen is dan één keer door de input, zonder hashen en zonder geheugen aan te vragen
tijdens het tellen.

![Twaalf ID's uit het voorbeeld geteld in een array van tien vakjes, elk ID is zijn eigen index](05-telling.png)

### 3. Gesorteerd invoegen met binary search
`build_sorted_list` loopt de telling-array af en zet elk ID dat minstens één keer voorkomt op de
juiste plek in een lijst die gesorteerd is op telling. `recursive_binary_search` vindt die plek:
steeds het midden bekijken en de helft wegstrepen kost ongeveer 10 stappen bij 1000 elementen, in
plaats van tot 1000 stappen als je de lijst van voor naar achter doorloopt. Part 1 pakt de drie
achteraan, part 2 de drie vooraan.

![Tabel van build_sorted_list: per ID de telling, of het overgeslagen of ingevoegd wordt, en de lijst daarna](06-sorteren.png)

![Binary search voor ID 9 met telling 2: floor, ceil en pointer per stap tot de invoegplek 3](07-binary-search.png)

![Invoegen op plek 3: de ID's 7 en 3 schuiven een plek naar rechts; plus de randgevallen lege lijst en achteraan](08-insert.png)

![De gesorteerde lijst met de eerste drie voor part 2 en de laatste drie voor part 1, vermenigvuldigd](09-antwoord.png)

### 4. Wat ik bewust niet heb gedaan
Je kunt ook alleen de top 3 en de bodem 3 bijhouden. Ik kies voor een volledig gesorteerde lijst:
dan werkt de oplossing nog als de vraag verandert naar "de top 5" of "de mediaan". Ik heb ook een
ring buffer (deque) overwogen, die bij invoegen alleen de kortste kant opschuift. Gemeten was de
gewone groeiende array zo'n 12% sneller: bij hooguit 1000 ID's is opschuiven goedkoop, en de extra
rekenstap die een ring buffer bij elke lookup in de binary search doet (de positie omrekenen rond
het einde van de buffer), kost meer dan het oplevert.

## Timing (`cargo bench`, mediaan)
Parse: 6,0 µs · Part 1: 9,2 µs · Part 2: 9,2 µs

*Zelf vast? Gebruik `/student-stuck` of `/student-deep-dive` in Claude Code.*

## Zelf renderen

De plaatjes komen uit [scene.py](scene.py) ([Manim Community](https://www.manim.community/)).

```sh
uv tool install manim --python 3.12
manim -s -qm docs/day01/scene.py Frame01Vraag Frame02Overzicht Frame03Bytes Frame04ParseLus 
    Frame05Telling Frame06Sorteren Frame07BinarySearch Frame08Insert Frame09Antwoord
```

`-s` slaat alleen het laatste frame op als PNG; de plaatjes komen in `media/images/scene/`.
