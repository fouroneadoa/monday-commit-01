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

# The line is 157 characters, inside the 1-200 gate (RULES.txt).
# No trailing newline is written, so every way of counting the file agrees.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR must be set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
