"""Zet de uitleg uit docs/dayXX/README.md als //!-blok bovenaan src/dayXX.rs.

Gebruik (vanuit de repo-root): python .claude/skills/teacher-document/sync_doc.py 02 [--check]
--check schrijft niets en meldt alleen of beide plekken identiek zijn.
"""
import re
import sys
from pathlib import Path

day = sys.argv[1]
check = "--check" in sys.argv
readme = Path(f"docs/day{day}/README.md").read_text(encoding="utf-8")
src_path = Path(f"src/day{day}.rs")
src = src_path.read_text(encoding="utf-8")

# Alles vanaf "## Zelf renderen" is README-only.
text = readme.split("\n## Zelf renderen", 1)[0].rstrip("\n")
lines = []
skip_blank = False
for line in text.split("\n"):
    if line.startswith("!["):  # plaatjes alleen in de README
        skip_blank = True
        if lines and lines[-1] == "":
            lines.pop()
        continue
    if skip_blank and line == "":
        skip_blank = False
        lines.append("")
        continue
    skip_blank = False
    if line.startswith("De code: ["):
        line = f"Ook te lezen in `docs/day{day}/README.md`."
    lines.append(line)

# Meerdere plaatjes achter elkaar laten dubbele lege regels achter: samenvoegen.
lines = [l for i, l in enumerate(lines) if not (l == "" and i > 0 and lines[i - 1] == "")]

block ="\n".join(("//! " + l) if l else "//!" for l in lines) + "\n"

m = re.match(r"((?://!.*\n)+)", src)
current = m.group(1) if m else ""
if check:
    print("identiek" if current == block else "VERSCHIL")
    sys.exit(0 if current == block else 1)
src_path.write_text(block + src[len(current):], encoding="utf-8", newline="\n")
print(block)
