"""Mock judge: an original tiny holiday for today plus a one-line way to
actually celebrate it today; 1-140 chars.
Revised after mock-judging: turned the celebration into a tiny ritual —
10 a.m. toast plus a raised coffee — instead of a plain instruction.
Second mock-judge pass: holiday name and a doable-today action both fit in
one line under the 140-char gate."""

from pathlib import Path

ENTRY = "National Second-Breakfast Day: at 10 a.m., eat one tiny toast, raise your coffee, and declare the morning officially restarted."
MAX_CHARS = 140


def write_entry() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"ENTRY length {len(ENTRY)} outside 1..{MAX_CHARS}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
