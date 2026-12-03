"""Frames bij dag 2: het hele algoritme in slides.

Render: manim -s -qm docs/day02/scene.py Frame01Vraag Frame02Overzicht Frame03Cirkel Frame04Step \
        Frame05Toestand Frame06Overgang Frame07Part1 Frame08Gretig Frame09Formule Frame10Bitmask

Doorlopende voorbeelden (zelfbedacht): part 1 met "gbrrv", part 2 met "gvrogv".
"""

from manim import *

MONO = "Consolas"
MUTED = GRAY_B
KEEP = TEAL
DROP = GRAY_D
ACTIVE = GOLD
STATE_COLOR = TEAL
COUNTER_COLOR = GOLD
LETTERS = "roygbv"
COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
TOTAL = 10


def step(f: int, t: int) -> int:
    return (t + 6 - 1 - f) % 6 + 1


def header(n: int, text: str) -> VGroup:
    num = Text(f"{n}/{TOTAL}", font=MONO, font_size=24, color=MUTED)
    return VGroup(num, Text(text, font_size=34)).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.4)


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


def bit_row(bits: str, colors: list, size: float = 0.42) -> VGroup:
    cells = VGroup()
    for bit, color in zip(bits, colors):
        cells.add(cell(bit, color, size, 0.35 if bit == "1" else 0, int(size * 48)))
    return cells.arrange(RIGHT, buff=0.05)


U16_COLORS = [STATE_COLOR] * 3 + [COUNTER_COLOR] * 13


def u16(color_idx: int, counter: int, size: float = 0.42) -> VGroup:
    return bit_row(format(color_idx, "03b") + format(counter, "013b"), U16_COLORS, size)


def table(rows: list, widths: list, size: int = 20, row_h: float = 0.42, colors=None) -> VGroup:
    out = VGroup()
    for r, row in enumerate(rows):
        x = 0.0
        for c, s in enumerate(row):
            color = MUTED if r == 0 else (colors[r] if colors else WHITE)
            out.add(Text(s, font=MONO, font_size=size, color=color).move_to([x, -r * row_h, 0], aligned_edge=LEFT))
            x += widths[c]
    out.add(Line([0, -row_h / 2, 0], [sum(widths) - 0.3, -row_h / 2, 0], color=DROP, stroke_width=2))
    return out


def letter(c: str, size: int = 26) -> Text:
    return Text(c, font=MONO, font_size=size, color=COLORS[LETTERS.index(c)])


class Frame01Vraag(Scene):
    def construct(self):
        self.add(header(1, "De vraag (dag 2: Fulminating Farmland)"))

        n = 18
        size = 0.62
        cells = VGroup()
        for i in range(n):
            l = LETTERS[i % 6]
            col = COLORS[i % 6]
            cells.add(cell(l, col, size, 0.3, 26))
        cells.arrange(RIGHT, buff=0.04).move_to(UP * 1.75)
        more = code("…", 30, MUTED).next_to(cells, RIGHT, buff=0.15)
        robot = Triangle(color=WHITE, fill_opacity=1).scale(0.14).rotate(PI).next_to(cells[0], UP, buff=0.1)
        start = Text("start", font_size=20, color=MUTED).next_to(robot, UP, buff=0.08)
        self.add(cells, more, robot, start)

        # Voorbeeld part 1: "gbr" -> 3 + 1 + 2
        hops = [(0, 3, "g"), (3, 4, "b"), (4, 6, "r")]
        for a, b, l in hops:
            arc = ArcBetweenPoints(cells[a].get_bottom() + DOWN * 0.05, cells[b].get_bottom() + DOWN * 0.05,
                                   angle=PI / 1.6, color=COLORS[LETTERS.index(l)], stroke_width=3).add_tip(tip_length=0.15)
            self.add(arc, code(str(b - a), 20, COLORS[LETTERS.index(l)]).next_to(arc, DOWN, buff=0.08))

        text = VGroup(
            Text("Een robot staat op een eindeloze rij die steeds roygbv herhaalt, en begint op r.", font_size=22),
            Text("Elke instructie is een kleur: ga naar de eerstvolgende plek met die kleur (altijd vooruit).", font_size=22),
            VGroup(Text("Part 1:", font_size=22, color=ACTIVE),
                   Text("volg de instructies op volgorde. Hoe ver loop je in totaal?", font_size=22)).arrange(RIGHT, buff=0.15),
            code('voorbeeld "gbr":  3 + 1 + 2 = 6', 20, MUTED),
            VGroup(Text("Part 2:", font_size=22, color=KEEP),
                   Text("herschik de instructies zo dat elke stap zo ver mogelijk is.", font_size=22)).arrange(RIGHT, buff=0.15),
            Text("Kies dus steeds de letter die vanaf hier de grootste afstand geeft. Hoe ver loop je dan?", font_size=22),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT).next_to(cells, DOWN, buff=1.05)
        self.add(text)
        self.add(caption("Dezelfde kleur nogmaals = een volle ronde. Zelfbedacht voorbeeld; hierna: mijn oplossing."))


class Frame02Overzicht(Scene):
    def construct(self):
        self.add(header(2, "Overzicht: twee parts, geen hulpstructuur"))

        def box(main: str, sub: str, w: float = 4.6, color=KEEP) -> VGroup:
            r = RoundedRectangle(width=w, height=1.0, corner_radius=0.12, color=color)
            t = VGroup(Text(main, font_size=24), code(sub, 18, MUTED)).arrange(DOWN, buff=0.08)
            return VGroup(r, t.move_to(r))

        inp = box("input: één regel letters", 'parts halen eerst witruimte weg', 6.0)
        p1a = box("part1: statemachine", "per letter één overgang", color=STATE_COLOR)
        p1b = box("teller = afstand", "machine & COUNTER_MASK", color=STATE_COLOR)
        p2a = box("part2: welke kleuren?", "één byte, bit i = kleur i", color=ACTIVE)
        p2b = box("formule", "6·n − (6 − kleinste)", color=ACTIVE)
        left = VGroup(p1a, p1b).arrange(DOWN, buff=0.7)
        right = VGroup(p2a, p2b).arrange(DOWN, buff=0.7)
        cols = VGroup(left, right).arrange(RIGHT, buff=1.2)
        VGroup(inp, cols).arrange(DOWN, buff=0.8).shift(DOWN * 0.1)
        self.add(inp, cols)
        for a, b in ((inp, p1a), (inp, p2a), (p1a, p1b), (p2a, p2b)):
            self.add(Arrow(a.get_bottom(), b.get_top(), buff=0.05, stroke_width=3))
        self.add(code("step()", 20, ACTIVE).next_to(Line(p1a.get_bottom(), p1b.get_top()), RIGHT, buff=0.15))
        self.add(code("trailing zeros", 20, ACTIVE).next_to(Line(p2a.get_bottom(), p2b.get_top()), RIGHT, buff=0.15))
        self.add(caption("Part 1 loopt één keer door de input en telt stappen. Part 2 simuleert niets:",
                         "het kijkt alleen welke kleuren voorkomen en vult een formule in."))


class Frame03Cirkel(Scene):
    def construct(self):
        self.add(header(3, "color_index: de zes kleuren op een cirkel"))
        center, radius = LEFT * 3.3 + DOWN * 0.05, 1.75
        nodes = []
        for i, (l, c) in enumerate(zip(LETTERS, COLORS)):
            ang = PI / 2 - i * TAU / 6
            pos = center + radius * np.array([np.cos(ang), np.sin(ang), 0])
            dot = Circle(radius=0.42, color=c, fill_opacity=0.35).move_to(pos)
            self.add(dot, code(l, 34).move_to(dot),
                     code(str(i), 22, MUTED).move_to(center + (radius + 0.72) * np.array([np.cos(ang), np.sin(ang), 0])))
            nodes.append(dot)
        self.add(VGroup(Text("met de klok mee", font_size=22, color=MUTED), Text("= vooruit", font_size=22, color=MUTED))
                 .arrange(DOWN, buff=0.1).move_to(center))

        rows = [["letter", "index"]] + [[l, str(i)] for i, l in enumerate(LETTERS)] + [["anders", "fout: stop"]]
        t = table(rows, [1.6, 1.4], size=24, row_h=0.5).move_to(RIGHT * 3.6 + DOWN * 0.1)
        self.add(t)
        self.add(caption("Het patroon roygbv herhaalt zich eindeloos, dus het is een cirkel van 6 plekken.",
                         "De robot begint op r (index 0). Meer hoef je over de rij niet te onthouden."))


class Frame04Step(Scene):
    def construct(self):
        self.add(header(4, "step(van, naar): afstand vooruit, 1 t/m 6"))

        f = code("step(van, naar) = (naar + 6 − 1 − van) % 6 + 1", 26, ACTIVE).move_to(UP * 2.4)
        self.add(f)

        size = 0.55
        grid = VGroup()
        for fr in range(6):
            row = VGroup()
            for to in range(6):
                s = step(fr, to)
                row.add(cell(str(s), ACTIVE if fr == to else KEEP, size, 0.4 if fr == to else 0.1, 24))
            grid.add(row.arrange(RIGHT, buff=0.05))
        grid.arrange(DOWN, buff=0.05).move_to(LEFT * 2.2 + DOWN * 0.4)
        for i, l in enumerate(LETTERS):
            self.add(letter(l, 24).next_to(grid[0][i], UP, buff=0.15))
            self.add(letter(l, 24).next_to(grid[i][0], LEFT, buff=0.2))
        self.add(grid, Text("naar →", font_size=20, color=MUTED).next_to(grid, UP, buff=0.55),
                 Text("van ↓", font_size=20, color=MUTED).next_to(grid, LEFT, buff=0.65).shift(UP * 1.3))

        steps = VGroup(
            Text("Voorbeeld o (1) → b (4):", font_size=22),
            code("(4 + 6 − 1 − 1) % 6 + 1 = 8 % 6 + 1 = 3", 20),
            Text("Voorbeeld b (4) → b (4):", font_size=22),
            code("(4 + 6 − 1 − 4) % 6 + 1 = 5 + 1 = 6", 20),
            Text("% 6 geeft 0..5; −1 en +1 schuiven dat", font_size=20, color=MUTED),
            Text("naar 1..6. Zelfde kleur = volle ronde,", font_size=20, color=MUTED),
            Text("zonder if van == naar (branchless).", font_size=20, color=MUTED),
            Text("+6 voorkomt een negatief getal.", font_size=20, color=MUTED),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to(RIGHT * 3.4 + DOWN * 0.4)
        self.add(steps)
        self.add(caption("De hele tabel volgt uit één formule. De diagonaal (zelfde kleur) is altijd 6."))


class Frame05Toestand(Scene):
    def construct(self):
        self.add(header(5, "De toestand van part 1 in één 16-bit getal"))

        row = u16(0, 0, 0.5).move_to(UP * 0.9)
        bs = Brace(row[:3], UP, color=STATE_COLOR)
        bc = Brace(row[3:], UP, color=COUNTER_COLOR)
        self.add(row, bs, bc,
                 Text("kleur (3 bits)", font_size=22, color=STATE_COLOR).next_to(bs, UP, buff=0.1),
                 Text("teller = afstand tot nu toe (13 bits)", font_size=22, color=COUNTER_COLOR).next_to(bc, UP, buff=0.1))
        idx = VGroup(*[code(str(15 - i), 16, MUTED).next_to(row[i], DOWN, buff=0.1) for i in range(16)])
        self.add(idx)

        consts = VGroup(
            code("STATE_SHIFT  = 13"),
            code("STATE_MASK   = 0b111 << 13       = 1110000000000000", 22, STATE_COLOR),
            code("COUNTER_MASK = (1 << 13) − 1     = 0001111111111111", 22, COUNTER_COLOR),
            code("start: machine = color_index('r') << 13 = 0   (kleur r, teller 0)"),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).next_to(idx, DOWN, buff=0.6)
        self.add(consts)
        self.add(caption("Kleur en afstand zitten samen in één getal (bit-packing): de hele statemachine past in één register.",
                         "Let op: 13 bits = hooguit 8191. Lange inputs kunnen dat overschrijden."))


class Frame06Overgang(Scene):
    def construct(self):
        self.add(header(6, "Eén overgang: uitpakken, optellen, inpakken"))

        lines = [
            ("machine", u16(0, 12, 0.32), "kleur r, teller 12"),
            ("(m & STATE_MASK) >> 13", bit_row("000", [STATE_COLOR] * 3, 0.32), "state = 0 (r)"),
            ("m & COUNTER_MASK", bit_row(format(12, "013b"), [COUNTER_COLOR] * 13, 0.32), "counter = 12"),
            ("+ step(state, target)", None, "12 + step(r, v) = 17"),
            ("target << 13 | counter", u16(5, 17, 0.32), "kleur v, teller 17"),
        ]
        group = VGroup()
        for label, bits, note in lines:
            l = code(label, 20)
            n = code(note, 20, ACTIVE)
            group.add(VGroup(l, bits if bits is not None else VGroup(), n))
        # Kolommen uitlijnen: labels links, bits in het midden (rechts uitgelijnd), notities rechts
        y = 1.9
        for l, bits, n in group:
            l.move_to([-6.7, y, 0], aligned_edge=LEFT)
            if len(bits):
                bits.move_to([2.8, y, 0], aligned_edge=RIGHT)
            n.move_to([3.05, y, 0], aligned_edge=LEFT)
            y -= 0.95
        self.add(group)
        self.add(code("instructie: v", 24).move_to(UP * 2.75 + RIGHT * 4.2))
        self.add(caption("De bits schuiven niet door elkaar: kleur blijft in de bovenste 3, teller in de onderste 13.",
                         "Geen if in deze stap: alleen AND, schuiven, optellen en OR."))


class Frame07Part1(Scene):
    def construct(self):
        self.add(header(7, 'part1 op "gbrrv": één overgang per letter'))

        rows = [["van → naar", "step", "teller", "machine (kleur | teller)"]]
        f, cnt = 0, 0
        for c in "gbrrv":
            t = LETTERS.index(c)
            s = step(f, t)
            cnt += s
            bits = format(t, "03b") + " | " + format(cnt, "013b")
            rows.append([f"{LETTERS[f]} → {c}", str(s), str(cnt), bits])
            f = t
        colors = [None, WHITE, WHITE, WHITE, ACTIVE, WHITE]
        t = table(rows, [2.2, 1.2, 1.4, 5.0], size=24, row_h=0.6, colors=colors).move_to(UP * 0.4)
        self.add(t)
        self.add(code("antwoord = machine & COUNTER_MASK = 17", 26, ACTIVE).next_to(t, DOWN, buff=0.6))
        self.add(caption("Start op r met teller 0. r → r kost een volle ronde (6), niet 0.",
                         "Eén keer door de input, alleen één 16-bit getal als geheugen."))


class Frame08Gretig(Scene):
    def construct(self):
        self.add(header(8, 'part 2 op "gvrogv": steeds de verste stap kiezen'))

        rows = [["staat op", "nog over", "kies", "afstand", "totaal"]]
        rest = list("gvrogv")
        pos, tot = 0, 0
        while rest:
            best = max(rest, key=lambda c: step(pos, LETTERS.index(c)))
            d = step(pos, LETTERS.index(best))
            rows.append([LETTERS[pos], "".join(sorted(rest, key=LETTERS.index)), best, str(d), str(tot + d)])
            rest.remove(best)
            tot += d
            pos = LETTERS.index(best)
        t = table(rows, [1.8, 2.2, 1.3, 1.8, 1.5], size=24, row_h=0.55).move_to(UP * 0.3)
        self.add(t)
        self.add(code("volgorde: r, v, g, o  =  eerst rood, dan de kleuren van hoog naar laag", 22, ACTIVE)
                 .next_to(t, DOWN, buff=0.5))
        self.add(caption("Dit is wat de puzzel vraagt, maar de code doet dit níet: het is hier alleen om het patroon te zien.",
                         "De robot eindigt altijd op de kleinste niet-rode kleur (hier o)."))


class Frame09Formule(Scene):
    def construct(self):
        self.add(header(9, "Waarom 6·n − (6 − kleinste) klopt"))

        # Getallenlijn 0..36 met een tik per ronde
        unit = 0.33
        origin = LEFT * 6.0 + UP * 1.6
        line = Line(origin, origin + RIGHT * unit * 36, color=MUTED)
        self.add(line)
        for k in range(0, 37, 6):
            p = origin + RIGHT * unit * k
            self.add(Line(p + UP * 0.12, p + DOWN * 0.12, color=MUTED), code(str(k), 16, MUTED).next_to(p, DOWN, buff=0.15))
        hops = [("r", 6), ("v", 5), ("v", 6), ("g", 4), ("g", 6), ("o", 4)]
        x = 0
        for c, d in hops:
            a = origin + RIGHT * unit * x
            b = origin + RIGHT * unit * (x + d)
            col = COLORS[LETTERS.index(c)]
            self.add(ArcBetweenPoints(a, b, angle=-PI / 2, color=col, stroke_width=3),
                     code(c, 18, col).move_to((a + b) / 2 + UP * 0.55))
            x += d
        end = origin + RIGHT * unit * 31
        self.add(Dot(end, color=ACTIVE), code("31", 20, ACTIVE).next_to(end, DOWN, buff=0.45))

        proof = VGroup(
            Text("1. De totale afstand is gewoon de eindpositie op deze lijn.", font_size=22),
            Text("2. Gretig betekent: eerst alle r, dan de kleuren van hoog naar laag (zie 8/10).", font_size=22),
            Text("    Zelfde kleur = 6. Eerste wissel r → c = c. Daarna c → lagere d = 6 − (c − d).", font_size=22),
            Text("3. Tel je alle wissels op, dan valt alles weg behalve de laatste kleur s:", font_size=22),
            code("   r→v 5  +  v→g 6−(5−3)=4  +  g→o 6−(3−1)=4  =  6·2 + 1", 20, MUTED),
            Text("4. Dus: totaal = 6·(n − 1) + s = 6·n − (6 − s)", font_size=22, color=ACTIVE),
            code("   6·6 − (6 − 1) = 31,  met s = o = 1", 20, MUTED),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(line, DOWN, buff=1.1).set_x(0)
        self.add(proof)
        self.add(caption("Alleen n (lengte) en s (kleinste niet-rode kleur) bepalen het antwoord.",
                         "Staat er alleen r in de input? Dan is elke stap een volle ronde: totaal 6·n (s = 6)."))


class Frame10Bitmask(Scene):
    def construct(self):
        self.add(header(10, "part2: kleinste niet-rode kleur met één byte"))

        idx_colors = [WHITE, WHITE] + COLORS[::-1]
        present = 0
        for c in "gvrogv":
            present |= 1 << LETTERS.index(c)
        a = present
        b = a & ~1 & 0xFF
        c_ = b | 1 << 6
        steps = [
            ('present |= 1 << color_index(c)', format(a, "08b")),
            ("& ~1          (rood weg)", format(b, "08b")),
            ("| 1 << 6      (schildwacht)", format(c_, "08b")),
        ]
        header_row = VGroup()
        for bit in range(7, -1, -1):
            lab = LETTERS[bit] if bit < 6 else str(bit)
            header_row.add(code(lab, 22, COLORS[bit] if bit < 6 else MUTED))
        rows = VGroup()
        for cap, bits in steps:
            row = bit_row(bits, idx_colors, 0.5)
            rows.add(VGroup(code(cap, 22).next_to(row, LEFT, buff=0.5), row))
        rows.arrange(DOWN, buff=0.3, aligned_edge=RIGHT).move_to(UP * 1.1 + RIGHT * 1.6)
        for h, c in zip(header_row, rows[0][1]):
            h.next_to(c, UP, buff=0.15)
        self.add(header_row, rows)
        last = rows[2][1]
        self.add(SurroundingRectangle(last[1], color=WHITE, buff=0.04))
        br = Brace(last[7:], DOWN)
        self.add(br, code("trailing zeros = 1 → s = o", 22, ACTIVE).next_to(br, DOWN, buff=0.15).align_to(last, RIGHT))

        out = VGroup(
            code('"gvrogv":  6·6 − (6 − 1) = 31', 24, ACTIVE),
            code('"rrr":     present 00000001 → & ~1 → 0 → | 1<<6 → s = 6 → 6·3 − 0 = 18', 20, MUTED),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).to_edge(DOWN, buff=1.35)
        self.add(out)
        self.add(caption("Bit i = kleur i komt voor. Trailing zeros (nullen vanaf rechts) tellen is één processorinstructie.",
                         "De schildwacht (bit 6) zorgt dat er altijd een bit aan staat: geen if voor \"geen kleur\"."))
