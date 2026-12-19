"""Save the Burnt Rice: a three-step kitchen rescue (v3).

Writes the 3-step entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and prints it.
"""

import os

STEPS = [
    "1. Off heat onto wet towel, lid cracked far side 2 min: scorch stops, smoke vents.",
    "2. Lift flat layers to a bowl; stop at first cream grains or dry crunch, never scrape.",
    "3. Press onion half cut-side down on top, cover 5 min to pull smoke out; discard, fork-fluff once.",
]


def main() -> None:
    entry = "\n".join(STEPS) + "\n"

    assert len(STEPS) == 3, "entry must have exactly 3 steps"
    assert entry.count("\n") == 3, "entry must be 3 lines, each ending in a newline"
    assert all(step.startswith(f"{i}. ") for i, step in enumerate(STEPS, start=1))
    # Gate is 280; keep at least 5 of margin on both counts (target <= 272).
    assert len(entry) <= 280 - 5, f"entry is {len(entry)} characters, too close to the 280 gate"
    assert len(entry.encode("utf-8")) <= 280 - 5, "entry bytes too close to the 280 gate"
    assert all(step.endswith(".") and "  " not in step for step in STEPS)
    entry.encode("ascii")  # raises if any character is non-ASCII

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="ascii", newline="\n") as fh:
        fh.write(entry)

    print(entry, end="")


if __name__ == "__main__":
    main()
