# 64-Maze Blitz — Fastest Python Solver

[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/calebakinjomo/maze-blitz-64-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/calebakinjomo/maze-blitz-64-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) on make.fun.

`main.py` (Python 3.13, standard library only) reads a batch of mazes from
`/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the
fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

Design: breadth-first search, layer by layer, over a flat grid padded with
walls, using plain lists and integer index arithmetic — no dicts, no sets,
no (row, col) coordinate pairs.
