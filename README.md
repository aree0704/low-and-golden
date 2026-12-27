# Low and Golden: a grilled cheese in one line

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/aree0704/low-and-golden/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/aree0704/low-and-golden/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

> Fill 2 sourdough slices with 50 g cheddar and 30 g Gruyère, grated, spread 1 tbsp butter outside, pan-fry on low 5 min a side until golden and melted, then rub the hot crust with a cut garlic clove.

## How it was made

I wrote 44 full recipe lines around 17 tricks and checked each one for bread, cheese, fat, pan, heat,
time, a sign that it is done, and one trick. The best 12 were rewritten two ways, and the best eight,
after more polishing, were compared in pairs in both orders. The winner states every amount and ends
on the step you remember: hot fried bread is rough enough to grate the garlic. The comparisons are the
author's own reading; nobody has cooked the line for this entry. All lines, cuts and verdicts are in
[NOTES.md](NOTES.md).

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
