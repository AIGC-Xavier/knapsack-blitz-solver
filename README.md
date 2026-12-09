# knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/AIGC-Xavier/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/AIGC-Xavier/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Fast exact 0/1 knapsack solver for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty.

For each case, the largest total value of a set of items, each taken at most once, whose total weight is at most the capacity W.

## Run it

```sh
python3 main.py
```

As graded, the program reads `/input/<id>.in` and writes `/output/<id>.out`. If `/input` holds no `.in` file, it reads the batch from standard input and writes the answers to standard output.

## How it works

Per case, usable items are those with weight at most W and value above 0. The method is picked per case:

- every usable item fits: the answer is the sum of their values;
- at most 30 usable items: meet in the middle, with dominated subset pairs pruned;
- otherwise the cheaper of a DP over capacities and a DP over values, both kept fast with list comprehensions / in-place updates.

---

<sub>Entered on [make.fun](https://make.fun/?ref=qc1m54x9&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
