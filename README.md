# Low and Golden: a grilled cheese in one line

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/aree0704/low-and-golden/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/aree0704/low-and-golden/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

> Spread 1 tbsp butter outside 2 sourdough slices, press on 1 tbsp grated Parmesan, fill with 80 g grated cheddar, pan-fry covered on low 4 min, then flip and fry uncovered 4 min until crisp and molten.

## How it was made

I wrote 44 full recipe lines around 17 tricks and checked each one for bread, cheese, fat, pan, heat,
time, a sign that it is done, and one trick. The best 12 were rewritten two ways, and the best eight,
after more polishing, were compared in pairs in both orders. That gave a shortlist of ten, with a
garlic line first and the miso butter seventh.

Then two rounds of blind readers, asked by the entrant's planning assistant, turned that order over.
In the first, six readers put the miso butter first and the garlic line sixth. The assistant tightened
the wording of the best lines, and six new readers compared eight versions: miso butter with a blend
of two cheeses came first, and was entered.

The contest's judge disagreed: in the first official round the miso line came 1,249th of 2,235. So the
miso went. The assistant had six more readers compare six versions without it. The Parmesan crust with the lid on, then off, came first, and a plain recipe with no trick
came last with all six. The line above is that one, with "covered" moved so that it reads more easily.

The trick works in the pan: the lid holds the heat in while the first side fries, so the cheddar melts
early, and frying the second side without it lets the steam out, so the Parmesan crust stays crisp.
Nobody has cooked the line for this entry. All lines, cuts and verdicts are in [NOTES.md](NOTES.md).

## Run it

```
MAKEFUN_OUTPUT_DIR=out python3.13 main.py
python3.13 tests/check.py
python3.13 tests/count.py
```

`main.py` needs only the standard library. It writes the line to `/output/entry.txt`, or to the folder
in `MAKEFUN_OUTPUT_DIR`.

## Licence

MIT, see [LICENSE](LICENSE).
