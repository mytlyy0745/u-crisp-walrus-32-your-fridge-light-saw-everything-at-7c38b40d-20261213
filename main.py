#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

A single funny line spoken by the fridge light at 3 a.m., while somebody
stands at the open door eating a specific leftover.

The line is assembled from its four required parts, in order:
  1. the concrete leftover being eaten,
  2. the excuse whispered in the moment,
  3. who gets blamed at breakfast,
  4. the turn in the last clause.

Writes the line (1-160 characters, UTF-8, no trailing newline) to
$ENTRY_OUTPUT, defaulting to /output/entry.txt.
"""

import os

# The witness: the fridge light itself, precise to the minute.
witness = "I saw you at 3:04 a.m. eat"

# 1. The specific leftover, carrying its owner's warning label verbatim.
leftover = "Dana's DO-NOT-TOUCH tiramisu"

# 2. The excuse made in the moment, whispered to nobody.
excuse = "whispering 'expires tomorrow — rescuing it'"

# 3. Who gets blamed at breakfast.
blame = "by breakfast you'll blame the cat"

# 4. The turn: the last clause names the impossible culprit, deadpan.
twist = "a houseplant, Kevin"


def build_line() -> str:
    """Assemble the four required beats into one spoken line."""
    return f"{witness} {leftover}, {excuse} — {blame}, {twist}."


def validate(line: str) -> None:
    """Fail loudly if any competition requirement slips.

    Guards the 160-character cap, the single-line shape, and the order of
    the four required beats — leftover, excuse, breakfast blame, and the
    twist landing in the final clause.
    """
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert line == line.strip() and "\n" not in line, "line must be one clean line"
    beats = [leftover, excuse, blame, twist]
    assert all(beats), "every required beat must be non-empty"
    positions = [line.index(beat) for beat in beats]
    assert positions == sorted(positions), "required beats must appear in order"
    assert line.endswith(f"{twist}."), "the twist must be the last clause"


def main() -> None:
    line = build_line()
    validate(line)

    # An empty ENTRY_OUTPUT is treated as unset rather than crashing on open().
    output_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "wb") as fh:
        fh.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()
