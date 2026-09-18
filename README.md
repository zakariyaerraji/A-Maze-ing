*This project has been created as part of the 42 curriculum by zer-raji, houijjan.*


## Description

A terminal maze generator and solver in Python. The program reads a configuration file, generates a random maze, displays it in color, and writes the maze + solution to an output file.

Features:
- Recursive backtracker (DFS) maze generation
- Perfect maze mode (one path between entry/exit) or imperfect (multiple paths)
- Embedded "42" pattern as solid blocks
- BFS shortest-path solver
- Interactive menu: regenerate, show/hide path, change colors
- Reusable `mazegen` pip package

---

## Instructions

### Installation
make install


### Running

```bash
python3 a_maze_ing.py Configuration.txt
```

### Debug

```bash
make debug
```

### Lint

```bash
make lint
```


## Configuration File

The config file needs exactly 6 lines in `KEY=VALUE` format. Lines starting with `#` are ignored.

```
WIDTH=20
HEIGHT=15
ENTRY=1,1
EXIT=19,14
OUTPUT_FILE=output.txt
PERFECT=True
```

Optional: add `SEED=42` for reproducible mazes.

---

## Output File

The output file contains:
1. Hex grid (one row per line, one hex digit per cell)
2. Empty line
3. Entry coordinates: `x,y`
4. Exit coordinates: `x,y`
5. Path: `N`, `E`, `S`, `W` directions

Each hex digit encodes walls as bits: 0=North, 1=East, 2=South, 3=West.  
Bit set to 1 = wall closed, 0 = open.

---

## Algorithm

**Recursive Backtracker (DFS)**

Starts at entry, picks random unvisited neighbors, removes walls, and backtracks when stuck. This creates a spanning tree = perfect maze (one path between any two cells).

Why DFS?
- Simple to implement with a stack
- Naturally avoids large open areas
- Perfect maze property is guaranteed

When `PERFECT=False`, we randomly remove ~15% of walls after carving to add loops.

---

## Reusable Package

The `mazegen` module is pip-installable:

```bash
pip install dist/mazegen-1.0.0-py3-none-any.whl
```

Basic usage:

```python
from mazegen.generator import Maze

maze = Maze(20, 15, [1, 1], [19, 14], perfect=True, seed=42)
maze.carve()

for row in maze.grid:
    print([hex(c) for c in row])
```

Parameters: `width`, `height`, `entry`, `exit_`, `perfect`, `seed`

---

## Team

- **houijjan**: Parser, DFS maze generation
- **zer-raji**: BFS solver, maze generator, display, output file, packaging

We split the work early and coded in parallel. Main challenge was getting the "42" pattern to stay solid while keeping the rest of the maze connected.

---

## Resources
- [GeeksforGeeks - DFS](https://www.geeksforgeeks.org/depth-first-search-or-dfs-for-a-graph/)
- [GeeksforGeeks - BFS](https://www.geeksforgeeks.org/breadth-first-search-or-bfs-for-a-graph/)

### AI Usage

We used Claude for:
- Generating test cases for the parser error handling
