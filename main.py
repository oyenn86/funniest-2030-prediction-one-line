"""Funniest One-Line World Prediction for 2030.

Writes the single committed prediction to /output/entry.txt, as the
program/v1 harness requires: one plain-text line, English, at most
180 characters.
"""

import os

# Revision pass: trimmed "just" — the shorter line lands faster and the
# smaller text also wins an exact tie-break.
LINE = (
    "In 2030, kids will ask why Grandpa memorized phone numbers; "
    "Grandpa will ask why their shoes need a subscription to walk."
)

if not 1 <= len(LINE) <= 180:
    raise ValueError(f"line is {len(LINE)} characters, outside 1-180")
if "\n" in LINE:
    raise ValueError("prediction must be a single line")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
