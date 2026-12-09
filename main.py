"""64-Maze Blitz: fastest exact shortest-path solver for grid mazes.

Reads a batch of mazes from /input/<id>.in and writes one answer per maze
to /output/<id>.out: the minimum number of 4-directional steps from 'S' to
'E', or -1 when 'E' cannot be reached.

Method: breadth-first search, layer by layer, over a flat grid padded with
walls. The grid is a bytearray; a cell is marked visited by overwriting it
with '#', so each neighbour test is a single byte comparison and no distance
array is needed. When the exit cell is first reached, the current layer
number is the shortest distance.
"""

import os
import sys

WALL = 35  # ord('#')


def bfs(grid, start, goal, width):
    """Shortest 4-directional distance from start to goal, or -1."""
    grid[start] = WALL
    queue = [start]
    append = queue.append
    head = 0
    dist = 0
    while head < len(queue):
        dist += 1
        end = len(queue)
        while head < end:
            cur = queue[head]
            head += 1
            nb = cur - 1
            if grid[nb] != WALL:
                if nb == goal:
                    return dist
                grid[nb] = WALL
                append(nb)
            nb = cur + 1
            if grid[nb] != WALL:
                if nb == goal:
                    return dist
                grid[nb] = WALL
                append(nb)
            nb = cur - width
            if grid[nb] != WALL:
                if nb == goal:
                    return dist
                grid[nb] = WALL
                append(nb)
            nb = cur + width
            if grid[nb] != WALL:
                if nb == goal:
                    return dist
                grid[nb] = WALL
                append(nb)
    return -1


def solve(data):
    """Solve one batch; data is the raw input bytes, returns output bytes."""
    toks = data.split()
    total = int(toks[0])
    pos = 1
    out = []
    for _ in range(total):
        rows = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        width = cols + 2
        grid = bytearray(b'#' * ((rows + 2) * width))
        start = -1
        goal = -1
        for i in range(rows):
            row = toks[pos]
            pos += 1
            base = (i + 1) * width + 1
            grid[base:base + cols] = row
            j = row.find(b'S')
            if j >= 0:
                start = base + j
            j = row.find(b'E')
            if j >= 0:
                goal = base + j
        out.append(str(bfs(grid, start, goal, width)).encode())
    return b'\n'.join(out) + b'\n'


def main():
    try:
        names = sorted(os.listdir('/input'))
    except OSError:
        names = []
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
        result = solve(data)
        os.makedirs('/output', exist_ok=True)
        oname = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
        with open('/output/' + oname, 'wb') as f:
            f.write(result)
    else:
        # No /input mounted (local sample check): read stdin, write stdout.
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


main()
