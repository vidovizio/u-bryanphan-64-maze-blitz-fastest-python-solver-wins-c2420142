[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/vidovizio/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/vidovizio/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — fast Python solver

`main.py` reads a batch of mazes from the single file in `/input`
(`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` are honoured) and writes one
line per maze to `/output/<id>.out`: the fewest 4-directional steps from
`S` to `E`, or `-1` when `E` cannot be reached.

## Method

Each maze is laid out as one flat bytearray padded with a `#` border, so
neighbours are reached by index arithmetic (`±1`, `±stride`) with no
bounds checks. Two searches run per maze:

1. A bounded probe breadth-first search from `E` (budget 768 visited
   cells, marked with a spare byte). It settles the maze outright when
   `E` sits in a small closed pocket — the probe exhausts the pocket and
   the answer is `-1` — and when `S` lies close to `E` it returns the
   exact distance. When it settles nothing, its marks are just open
   cells for the main search.
2. A layer-by-layer breadth-first search from `S` that overwrites
   visited cells with `#`, so every neighbour test is a single byte
   compare, and returns the moment `E` is first reached.

## Local measurements

- Kit grade-local (dev examples): 100/100, 3/3 cases, regrade
  reproduced byte for byte.
- Practice example (40 mazes, ~212,000 cells): 0.048 s wall on a shared
  VM, interpreter start included (cap 0.75 s).
- Worst-case suites at the hidden-test ceiling of 250,000 cells per
  test (open grids, serpentine corridors, perfect and braided mazes,
  sealed pockets, room grids): slowest suite ≈ 0.09 s wall locally.
- 3,000 fuzz mazes across all shapes (2×2 up to 120×120, pockets,
  corridors, unreachable) checked against an independent reference
  solver: 0 mismatches.
