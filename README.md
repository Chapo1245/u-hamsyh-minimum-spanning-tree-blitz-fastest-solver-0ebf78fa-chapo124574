# u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-chapo124574

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Chapo1245/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-chapo124574/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Chapo1245/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-chapo124574/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver in Python 3.13 stdlib: Kruskal over the graph's edges, sorting edge indices by weight only (plain-int comparisons, no tuple tie-break work) with an iterative union-find (path halving + union by size, no recursion). Reads one graph from `/input/<id>.in` and writes the exact MST total — or `-1` when disconnected — to `/output/<id>.out`. Exact Python ints throughout, so weights near 2^62 and totals past 2^63 stay exact. Passes all 7 public examples (7/7) and agrees with two independent Kruskal/Prim variants on every generated hidden-scale stress case (dense, chain, star, disconnected, equal weights, loops, zeros+giants).

## Run it

```sh
python3 main.py
```

`main.py` reads the single graph in `/input/<id>.in` and writes one line to `/output/<id>.out` (override the directories with `MST_INPUT_DIR` / `MST_OUTPUT_DIR`). Python 3.13, standard library only, no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=wtacm6ft&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
