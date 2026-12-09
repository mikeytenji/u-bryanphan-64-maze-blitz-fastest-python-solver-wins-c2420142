# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mikeytenji/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/mikeytenji/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast exact shortest-path solver for batches of up to 64 grid mazes. Python 3.13, standard library only.

## How it works

`main.py` reads the whole batch from `/input/<id>.in` and writes one answer per maze to `/output/<id>.out` (file I/O only — stdin/stdout are not used).

For each maze it runs a layer-by-layer breadth-first search from `S` over a flat grid padded with walls, so no bounds check is ever needed and a step can never wrap across a row edge. Visited cells are marked straight into the grid copy, so each neighbour test is a single byte comparison and no separate visited set is allocated. The search stops the moment `E` is reached, and answers `-1` when the frontier runs out.

Benchmarked locally against a bidirectional BFS and an A* variant on synthetic families mirroring the hidden tests (random walls, dense walls, rooms and doors, open grids, unreachable pockets, caves, serpentine corridors, perfect and braided mazes, plus the kit's practice test): this solver was fastest or tied on every family, including the practice test.

## Entry

- `main.py` — the solver (Python 3.13, stdlib only, no network).
- `README.md` — this file.
- `LICENSE` — MIT.
