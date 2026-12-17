# burnt-rice-rescue
[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tungviperls-rgb/burnt-rice-rescue/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/tungviperls-rgb/burnt-rice-rescue/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

Entry for the make.fun bounty "Save the Burnt Rice: A Three-Step Kitchen Rescue":
https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea

## Brief

Write exactly three short steps, in English, that rescue the still-edible top
layer of a pot of rice whose bottom has scorched — using ordinary kitchen
items, keeping the grains fluffy rather than soggy, and cutting the burnt
smell without mixing burnt flecks into the saved rice.

## Approach

Stop the scorch first (cold, wet folded towel under the pot, no stirring or
scraping), then lift the rice off in shallow horizontal layers with a flat
rice paddle, leaving a finger-thick pale buffer layer above the dark crust
behind. Finally vent the steam with a fork, let a slice of plain white bread
absorb the smoke under a cover for five minutes, and fluff again — with no
added water, so the texture stays intact.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (Python 3, standard library only) writes the three numbered steps
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`), creates the
directory if needed, sets mode 0644, asserts exactly three numbered lines,
and prints the steps to stdout.
