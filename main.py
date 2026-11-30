"""The Monday Morning Commit Message — entry program.

Writes the single entry line (157 characters) to
``<output-dir>/entry.txt``. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable first, falling back to
``OUT_DIR`` when ``MAKEFUN_OUTPUT_DIR`` is not set, because the grader
only sets ``MAKEFUN_OUTPUT_DIR``.

Standard library only. Deterministic: the same line is written on
every run.
"""

import os

LINE = (
    "fix: the circuit breaker we added Friday to survive Monday traffic "
    "tripped at 09:00 on the first 12 requests and protected prod from "
    "every single one of them"
)

# The line's three beats (setup -> trip -> reframe), per the judge brief:
#   1. SETUP: Friday's circuit breaker was added to *survive* Monday traffic.
#   2. TRIP: it tripped at 09:00 on the first 12 requests.
#   3. REFRAME: it "protected prod from every single one of them" —
#      the safety device worked perfectly, and that is exactly why prod died.
# Two concrete anchors (Friday, 09:00 Monday, first 12 requests) keep the
# line specific and readable in a single glance. The line is 157
# characters, inside the 1-200 gate (RULES.txt). No trailing newline is
# written, so every way of counting the file agrees.

# Gate from RULES.txt: one single sentence, 1-200 characters, UTF-8.
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(line):
    """Verify the entry line against the RULES.txt gate before writing.

    A failure here is a hard error, not a warning — writing a line
    outside the gate would be a wasted submission slot.
    """
    # Must be valid UTF-8 (round-trip through encode/decode proves it).
    text = line.encode("utf-8").decode("utf-8")
    if not text.strip():
        raise ValueError("entry line must not be whitespace-only")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    # One sentence on one line: no line breaks, and no sentence-ending
    # full stop inside the line (this line has none by design — any '.'
    # would split the beat and read as a second sentence).
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line, no line breaks")
    if "." in text:
        raise ValueError("entry line must be one sentence, no '.' inside")
    if text != text.strip():
        raise ValueError("entry line must not start or end with whitespace")
    return text


def main():
    line = check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
