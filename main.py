"""Five Seconds to Explain the Glass — entry program.

Writes the cat's one-sentence defence to /output/entry.txt.
Deterministic: same input, same output, every run. One sentence,
142 characters (71% of the 200 limit), no apology, no confession.
"""

import os
from pathlib import Path

# The line, kept here as a fallback so the program is self-contained.
ENTRY = (
    "I gave that glass three warnings and two slow blinks to leave "
    "my sun-patch by noon, and it chose the floor, so technically, "
    "it evicted itself."
)


def main() -> None:
    here = Path(__file__).resolve().parent
    entry_file = here / "entry.txt"
    if entry_file.is_file():
        text = entry_file.read_text(encoding="utf-8").strip()
    else:
        text = ENTRY
    assert text == ENTRY, "entry.txt drifted from the embedded line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
