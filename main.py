#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue (v2).

Writes exactly three numbered rescue steps to entry.txt inside
$MAKEFUN_OUTPUT_DIR (falling back to /output), then prints them.
"""

import os
import stat

STEPS = [
    "1. Stand pot in 1cm cold water 60s; never stir, tilt lid away "
    "so smoky drips miss rice.",
    "2. Paddle top-down to a wide bowl; stop at first tan grains, "
    "leave 1cm buffer unscraped.",
    "3. Spread thin, fork-lift 2 min for fluff; bread on top 5 min "
    "soaks smoke, no water.",
]


def main() -> None:
    assert len(STEPS) == 3, "entry must contain exactly three steps"
    for index, step in enumerate(STEPS, start=1):
        assert step.startswith(f"{index}. "), f"step {index} misnumbered"
        assert "\n" not in step, f"step {index} must be a single line"
        step.encode("ascii")  # entry must stay plain ASCII

    entry = "\n".join(STEPS)
    assert len(entry.splitlines()) == 3, "output must be 3 lines"
    assert 1 <= len(entry) <= 265, "entry must fit the 280-char gate"
    assert len(entry.encode("utf-8")) <= 265, "entry bytes over gate"

    text = entry + "\n"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(text, end="")


if __name__ == "__main__":
    main()
