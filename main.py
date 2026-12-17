#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three numbered rescue steps to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output), then prints them.
"""

import os
import stat

STEPS = [
    "1. Move the pot onto a cold, wet folded towel for 1 minute to stop "
    "the scorch; never stir or scrape, or black flecks will streak the "
    "good rice.",
    "2. Holding a rice paddle flat, lift the rice in shallow layers into "
    "a wide, clean bowl, leaving a finger-thick pale layer above the "
    "dark crust behind.",
    "3. Fork-fluff to vent steam, lay plain white bread flat on top, "
    "cover 5 minutes to absorb smoke, discard the bread, and fluff "
    "again; add no water.",
]


def main() -> None:
    assert len(STEPS) == 3, "entry must contain exactly three steps"
    for index, step in enumerate(STEPS, start=1):
        assert step.startswith(f"{index}. "), f"step {index} misnumbered"
        assert "\n" not in step, f"step {index} must be a single line"

    text = "\n".join(STEPS) + "\n"
    assert len(text.strip().splitlines()) == 3, "output must be 3 lines"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(text, end="")


if __name__ == "__main__":
    main()
