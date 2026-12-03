"""Frames bij dag 1: het hele algoritme in slides.

Render: manim -s -qm docs/day01/scene.py Frame01Vraag Frame02Overzicht Frame03Bytes Frame04ParseLus \
        Frame05Telling Frame06Sorteren Frame07BinarySearch Frame08Insert Frame09Antwoord

Doorlopend voorbeeld (zelfbedacht): de input 3 7 3 9 1 7 3 4 9 3 6 7, één ID per regel.
"""

from manim import *

MONO = "Consolas"
MUTED = GRAY_B
KEEP = TEAL  # waar het om gaat
DROP = GRAY_D  # wat wegvalt / niet meedoet
ACTIVE = GOLD  # wat je nu bekijkt
TOTAL = 9

EXAMPLE = [3, 7, 3, 9, 1, 7, 3, 4, 9, 3, 6, 7]
COUNTS = [0, 1, 0, 4, 1, 0, 1, 3, 0, 2]  # ids[0..10] na parse_input


def header(n: int, text: str) -> VGroup:
    num = Text(f"{n}/{TOTAL}", font=MONO, font_size=24, color=MUTED)
    ttl = Text(text, font_size=34)
    return VGroup(num, ttl).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)


def caption(*lines: str) -> VGroup:
    return VGroup(*[Text(l, font_size=22, color=MUTED) for l in lines]).arrange(
        DOWN, buff=0.12
    ).to_edge(DOWN, buff=0.35)


def code(text: str, size: int = 22, color=WHITE) -> Text:
    return Text(text, font=MONO, font_size=size, color=color)


def cell(text: str, color, size: float = 0.6, fill: float = 0.3, font: int = 26) -> VGroup:
    box = Square(side_length=size, color=color, stroke_width=3)
    if fill:
        box.set_fill(color, opacity=fill)
    return VGroup(box, Text(text, font=MONO, font_size=font).move_to(box))


def bit_row(bits: str, colors: list, size: float = 0.55) -> VGroup:
    cells = VGroup()
    for bit, color in zip(bits, colors):
        cells.add(cell(bit, color, size, 0.35 if bit == "1" else 0, int(size * 48)))
    return cells.arrange(RIGHT, buff=0.06)


def table(rows: list, widths: list, size: int = 20, row_h: float = 0.42, colors=None) -> VGroup:
    """Rijen tekst in kolommen, links uitgelijnd. Rij 0 is de kop."""
    out = VGroup()
    for r, row in enumerate(rows):
        line = VGroup()
        x = 0.0
        for c, s in enumerate(row):
            color = MUTED if r == 0 else (colors[r] if colors else WHITE)
            t = Text(s, font=MONO, font_size=size, color=color)
            t.move_to([x, -r * row_h, 0], aligned_edge=LEFT)
            line.add(t)
            x += widths[c]
        out.add(line)
    rule = Line([0, -row_h / 2, 0], [sum(widths) - 0.3, -row_h / 2, 0], color=DROP, stroke_width=2)
    out.add(rule)
    return out


def id_list(ids: list, highlight=None, size: float = 0.62) -> VGroup:
    """Een rij vakjes met ID's (groot) en hun telling (klein eronder)."""
    group = VGroup()
    for i, x in enumerate(ids):
        color = ACTIVE if highlight and i in highlight else KEEP
        c = cell(str(x), color, size)
        cnt = Text(f"×{COUNTS[x]}", font=MONO, font_size=18, color=MUTED).next_to(c, DOWN, buff=0.1)
        group.add(VGroup(c, cnt))
    return group.arrange(RIGHT, buff=0.08)


class Frame01Vraag(Scene):
    def construct(self):
        self.add(header(1, "De vraag (dag 1: Dusty Shed)"))

        inp = VGroup(*[code(str(i), 30) for i in EXAMPLE]).arrange(RIGHT, buff=0.42)
        top = VGroup(Text("input: één ID per regel", font_size=24, color=MUTED), inp).arrange(DOWN, buff=0.3)
        top.move_to(UP * 1.9)
        self.add(top)

        def part(title: str, task: str, ex1: str, ex2: str, color) -> VGroup:
            r = RoundedRectangle(width=5.6, height=3.0, corner_radius=0.15, color=color)
            t = VGroup(
                Text(title, font_size=28, color=color),
                VGroup(*[Text(l, font_size=22) for l in task.split("|")]).arrange(DOWN, buff=0.08),
                code(ex1, 20, MUTED),
                code(ex2, 24),
            ).arrange(DOWN, buff=0.2)
            return VGroup(r, t.move_to(r))

        p1 = part("Part 1", "Vermenigvuldig de 3 ID's|die het vaakst voorkomen.",
                  "3 (4×), 7 (3×), 9 (2×)", "3 · 7 · 9 = 189", ACTIVE)
        p2 = part("Part 2", "Vermenigvuldig de 3 ID's|die het minst vaak voorkomen.",
                  "1, 4 en 6 (elk 1×)", "1 · 4 · 6 = 24", KEEP)
        VGroup(p1, p2).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.9)
        self.add(p1, p2)
        self.add(caption("Je vermenigvuldigt de ID's zelf, niet hoe vaak ze voorkomen. Alle ID's zijn kleiner dan 1000.",
                         "Het voorbeeld is zelfbedacht; vanaf de volgende slide: mijn oplossing."))


class Frame02Overzicht(Scene):
    def construct(self):
        self.add(header(2, "Overzicht: van tekst naar antwoord"))

        def box(main: str, sub: str, w: float = 5.2) -> VGroup:
            r = RoundedRectangle(width=w, height=0.95, corner_radius=0.12, color=KEEP)
            t = VGroup(Text(main, font_size=24), code(sub, 18, MUTED)).arrange(DOWN, buff=0.08)
            return VGroup(r, t.move_to(r))

        b1 = box("input: één ID per regel", '"3\\n7\\n3\\n9\\n..."')
        b2 = box("ids: telling per ID", "array van 1000 getallen, ids[ID] = telling")
        b3 = box("sorted_list: ID's op telling", "lijst van ID's, oplopend op telling")
        b4a = box("part1: laatste 3 ID's ×", "vaakst voorkomend", 4.0)
        b4b = box("part2: eerste 3 ID's ×", "minst voorkomend", 4.0)
        b4 = VGroup(b4b, b4a).arrange(RIGHT, buff=0.6)
        col = VGroup(b1, b2, b3, b4).arrange(DOWN, buff=0.5).shift(DOWN * 0.15)
        self.add(col)

        for a, b, name in ((b1, b2, "parse_input"), (b2, b3, "build_sorted_list")):
            arr = Arrow(a.get_bottom(), b.get_top(), buff=0.05, stroke_width=3)
            self.add(arr, code(name, 20, ACTIVE).next_to(arr, RIGHT, buff=0.2))
        for b in (b4a, b4b):
            self.add(Arrow(b3.get_bottom(), b.get_top(), buff=0.05, stroke_width=3))

        self.add(caption("Parse telt alleen. Beide parts bouwen dezelfde gesorteerde lijst en pakken een uiteinde."))


class Frame03Bytes(Scene):
    def construct(self):
        self.add(header(3, "Een cijfer lezen zonder string-naar-getal: byte & 0x0F"))

        colors = [DROP] * 4 + [KEEP] * 4
        rows = [("'7'  = 0x37", "00110111"), ("& 0x0F", "00001111"), ("= 7", "00000111")]
        group = VGroup()
        for cap, bits in rows:
            row = bit_row(bits, colors)
            group.add(VGroup(code(cap, 28).next_to(row, LEFT, buff=0.6), row))
        group.arrange(DOWN, buff=0.4, aligned_edge=RIGHT).move_to(UP * 0.5)
        line = Line(LEFT, RIGHT, color=MUTED).set_width(group[2][1].width + 0.2)
        self.add(group, line.next_to(group[2][1], UP, buff=0.18))

        top = group[0][1]
        b_hi, b_lo = Brace(top[:4], UP, color=DROP), Brace(top[4:], UP, color=KEEP)
        self.add(b_hi, Text("altijd 0011 bij '0'..'9'", font_size=22, color=MUTED).next_to(b_hi, UP, buff=0.1))
        self.add(b_lo, Text("het cijfer zelf", font_size=22, color=KEEP).next_to(b_lo, UP, buff=0.1))

        build = VGroup(
            code("id = id * 10 + (byte & 0x0F)", 24, ACTIVE),
            code("'4' '2' '7':  0·10+4 = 4  →  4·10+2 = 42  →  42·10+7 = 427", 22),
        ).arrange(DOWN, buff=0.2).next_to(group, DOWN, buff=0.6)
        self.add(build)
        self.add(caption("Per cijfer schuift het getal tot nu toe één plek op (×10) en komt het nieuwe cijfer erbij.",
                         "Werkt voor elk aantal cijfers; ~3,5× sneller dan een standaard string-naar-getal functie."))


class Frame04ParseLus(Scene):
    def construct(self):
        self.add(header(4, "parse_input: één keer door alle bytes"))

        rules = VGroup(
            code("byte is cijfer          →  id = id * 10 + (byte & 0x0F);  in_number = true"),
            code("geen cijfer, in_number  →  ids[id] += 1;  id = 0;  in_number = false"),
            code("geen cijfer, anders     →  niets  (bijv. de \\n na een \\r)"),
            code("na de lus, in_number    →  ids[id] += 1  (laatste regel zonder newline)"),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).scale(0.9).move_to(UP * 2.0)
        self.add(rules)

        rows = [
            ["byte", "id", "in_number", "actie"],
            ["'4'", "4", "true", "0·10 + 4"],
            ["'2'", "42", "true", "4·10 + 2"],
            ["'\\n'", "0", "false", "ids[42] += 1"],
            ["'7'", "7", "true", "0·10 + 7"],
            ["einde", "7", "true", "ids[7] += 1"],
        ]
        colors = [None, WHITE, WHITE, KEEP, WHITE, ACTIVE]
        t = table(rows, [1.6, 1.1, 2.0, 3.0], size=22, row_h=0.44, colors=colors)
        t.next_to(rules, DOWN, buff=0.75).set_x(0)
        self.add(code('mini-voorbeeld: "42\\n7"', 20, MUTED).next_to(t, UP, buff=0.15).align_to(t, LEFT), t)

        self.add(caption("Geen regels splitsen, geen strings, geen foutcontrole per regel: alleen bytes en twee variabelen.",
                         "Werkt ook met Windows-regeleindes (\\r\\n): de \\r sluit het getal af."))


class Frame05Telling(Scene):
    def construct(self):
        self.add(header(5, "Tellen in een vaste array: het ID ís de index"))

        inp = VGroup(*[code(str(i), 30) for i in EXAMPLE]).arrange(RIGHT, buff=0.42)
        top = VGroup(Text("input", font_size=24, color=MUTED), inp).arrange(RIGHT, buff=0.5).move_to(UP * 1.7)
        self.add(top)

        cells = VGroup(*[cell(str(c), KEEP if c else DROP, 0.8, 0.3 if c else 0, 30) for c in COUNTS])
        cells.arrange(RIGHT, buff=0.08).move_to(DOWN * 0.7)
        idx = VGroup(*[code(str(i), 20, MUTED).next_to(cells[i], DOWN, buff=0.15) for i in range(10)])
        self.add(cells, idx, Text("index = ID,  waarde = telling", font_size=22, color=MUTED).next_to(idx, DOWN, buff=0.2))
        self.add(code("ids", 24).next_to(cells, LEFT, buff=0.3))

        for t, i in zip(inp, EXAMPLE):
            if i == 3:
                self.add(Arrow(t.get_bottom(), cells[3].get_top(), buff=0.12, stroke_width=3,
                               max_tip_length_to_length_ratio=0.06, color=KEEP))
        self.add(code("elke 3: ids[3] += 1", 22, KEEP).move_to(UP * 0.75 + RIGHT * 3.2))

        self.add(caption("De echte code heeft 1000 vakjes (alle ID's zijn < 1000); hier 10. Geen hashen, geen zoeken.",
                         "Telling 0 betekent: dit ID komt niet voor."))


class Frame06Sorteren(Scene):
    def construct(self):
        self.add(header(6, "build_sorted_list: ID's op volgorde van telling"))

        rows = [["ID", "telling", "actie", "sorted_list daarna", "tellingen"]]
        colors = [None]
        lst = []
        for i, c in enumerate(COUNTS):
            if c == 0:
                rows.append([str(i), "0", "overslaan", "", ""])
                colors.append(DROP)
                continue
            if not lst:
                pos, act = 0, "lege lijst → toevoegen"
            else:
                pos = sum(1 for x in lst if COUNTS[x] <= c)
                act = f"binary search → plek {pos}"
            lst.insert(pos, i)
            rows.append([str(i), str(c), act, "[" + ", ".join(map(str, lst)) + "]",
                         "[" + ", ".join(str(COUNTS[x]) for x in lst) + "]"])
            colors.append(WHITE)
        t = table(rows, [0.8, 1.4, 4.0, 3.6, 2.6], size=19, row_h=0.43, colors=colors)
        t.move_to(DOWN * 0.15)
        self.add(t)

        self.add(code("voor elk id van 0 t/m 999:  ids[id] == 0 → overslaan;  anders binary search + invoegen", 20, ACTIVE)
                 .next_to(t, UP, buff=0.3))
        self.add(caption("De lus loopt de ID's op volgorde af. Daardoor staan ID's met een gelijke telling",
                         "vanzelf op volgorde van ID (1, 4, 6): een stabiele sortering."))


class Frame07BinarySearch(Scene):
    def construct(self):
        self.add(header(7, "recursive_binary_search: waar hoort ID 9 (telling 2)?"))

        rules = VGroup(
            code("pointer = (floor + ceil) / 2"),
            code("2 < telling[pointer]  →  zoek in [floor, pointer)"),
            code("anders                →  zoek in [pointer + 1, ceil)"),
            code("floor == ceil         →  klaar: plek = floor"),
        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)

        lst = [1, 4, 6, 7, 3]
        steps = [  # uit een simulatie van de Rust-code
            (0, 5, 2, "2 < 1? nee → floor = 3"),
            (3, 5, 4, "2 < 4? ja  → ceil = 4"),
            (3, 4, 3, "2 < 3? ja  → ceil = 3"),
            (3, 3, None, "floor == ceil → plek 3"),
        ]
        rows = VGroup()
        for floor, ceil, p, text in steps:
            cells = VGroup()
            for i, x in enumerate(lst):
                inside = floor <= i < ceil
                color = ACTIVE if i == p else (KEEP if inside else DROP)
                c = cell(str(COUNTS[x]), color, 0.55, 0.45 if i == p else (0.25 if inside else 0), 24)
                cells.add(c)
            cells.arrange(RIGHT, buff=0.06)
            fc = code(f"f={floor} c={ceil}" + (f" p={p}" if p is not None else ""), 20, MUTED)
            fc.next_to(cells, RIGHT, buff=0.35)
            expl = code(text, 20).next_to(cells, RIGHT, buff=2.6)
            rows.add(VGroup(cells, fc, expl))
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT)

        ids = VGroup(*[code(f"ID {x}", 16, MUTED).next_to(rows[0][0][i], UP, buff=0.1) for i, x in enumerate(lst)])
        body = VGroup(rules, VGroup(ids, rows)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(UP * 0.15)
        last = rows[3][0]
        gap = (last[2].get_right() + last[3].get_left()) / 2
        self.add(body, Line(gap + UP * 0.4, gap + DOWN * 0.4, color=ACTIVE, stroke_width=6))

        self.add(caption("De vakjes tonen de telling van elk ID in sorted_list. Elke stap halveert het zoekgebied.",
                         "< en niet <=: bij een gelijke telling rechts verder, dus een nieuw ID komt áchter gelijke tellingen."))


class Frame08Insert(Scene):
    def construct(self):
        self.add(header(8, "Invoegen in een lijst schuift de rest op"))

        before = id_list([1, 4, 6, 7, 3], highlight=None)
        after = id_list([1, 4, 6, 9, 7, 3], highlight={3})
        lab_b = Text("voor", font_size=24).next_to(before, LEFT, buff=0.5)
        lab_a = Text("na 9 invoegen op plek 3", font_size=24).next_to(after, LEFT, buff=0.5)
        top = VGroup(lab_b, before)
        bottom = VGroup(lab_a, after)
        VGroup(top, bottom).arrange(DOWN, buff=1.3).move_to(UP * 0.4)
        after.align_to(before, LEFT)
        lab_a.next_to(after, LEFT, buff=0.5)
        self.add(top, bottom)

        for i_from, i_to in ((3, 4), (4, 5)):
            self.add(Arrow(before[i_from].get_bottom(), after[i_to].get_top(), buff=0.1, stroke_width=3,
                           color=MUTED, max_tip_length_to_length_ratio=0.12))
        self.add(Arrow(UP * 0.5, DOWN * 0.3, buff=0, color=ACTIVE).next_to(after[3], UP, buff=0.1).shift(UP * 0.05))

        edge = VGroup(
            code("lege lijst             →  niets te zoeken  →  achteraan toevoegen"),
            code("plek == lengte         →  invoegen = achteraan toevoegen"),
        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(VGroup(top, bottom), DOWN, buff=0.6)
        self.add(edge)
        self.add(caption("Alles vanaf de plek schuift één naar rechts: bij hooguit 1000 ID's goedkoop.",
                         "Een ring buffer (deque) schuift minder, maar was gemeten ~12% trager."))


class Frame09Antwoord(Scene):
    def construct(self):
        self.add(header(9, "Het antwoord: de uiteinden van de lijst"))

        lst = id_list([1, 4, 6, 9, 7, 3], size=0.8).move_to(UP * 0.1)
        self.add(lst)
        b_lo = Brace(lst[:3], DOWN, color=KEEP)
        b_hi = Brace(lst[3:], UP, color=ACTIVE).shift(UP * 0.0)
        self.add(b_lo, b_hi)
        lo_txt = VGroup(code("part2: eerste 3 (minst vaak)", 22, KEEP), code("1 · 4 · 6 = 24", 26))
        lo_txt.arrange(DOWN, buff=0.12).next_to(b_lo, DOWN, buff=0.45)
        hi_txt = VGroup(code("part1: laatste 3 (vaakst)", 22, ACTIVE), code("9 · 7 · 3 = 189", 26))
        hi_txt.arrange(DOWN, buff=0.12).next_to(b_hi, UP, buff=0.2)
        self.add(lo_txt, hi_txt)

        self.add(caption("Oplopend op telling: de vaakst voorkomende ID's staan achteraan, de minst voorkomende vooraan.",
                         "Je vermenigvuldigt de ID's zelf, niet hun tellingen. (Getallen van het voorbeeld, niet de echte input.)"))
