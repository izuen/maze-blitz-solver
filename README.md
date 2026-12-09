# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun competition](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/izuen/maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![make.fun reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/izuen/maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A make.fun entry: a fast Python 3.13 exact shortest-path solver for batches of grid mazes.

`main.py` reads the batch from `/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

Method: breadth-first search, layer by layer, over a flat grid padded with walls. Cells are marked visited by overwriting them with `#`, so each neighbour test is a single byte comparison and no distance array is needed.

Verified locally: all 3 public examples pass (practice test of ~212,000 cells in ~64 ms, cap 750 ms), 200 random mazes match an independent reference BFS, and a worst-case batch of 244,800 open cells solves in ~110 ms.

## License

MIT. See [LICENSE](LICENSE).
