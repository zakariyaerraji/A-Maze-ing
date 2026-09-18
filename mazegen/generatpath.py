from collections import deque
from typing import Any
from .generator import Generat_Maze as Maze


def the_mouse(maze: Maze) -> list[Any]:
    visited: set[tuple[int, int]] = set()
    path: deque[tuple[int, int]] = deque()
    parent: dict[tuple[int, int], tuple[int, int]] = {}
    start = tuple(maze.entry)
    end = tuple(maze.exit_)
    cx, cy = maze.entry
    path.append((cx, cy))
    cx, cy = start
    visited.add((cx, cy))
    dirct: dict[tuple[int, int], str] = {}

    while path:
        current_cell = path.popleft()
        if current_cell == end:
            break
        else:
            x, y = current_cell
            cell_walls = maze.grid[y][x]

            if cell_walls & 1 == 0 and (x, y - 1) not in visited:
                path.append((x, y - 1))
                visited.add((x, y - 1))
                cx, cy = current_cell
                parent[(x, y - 1)] = (cx, cy)
                dirct[(x, y - 1)] = "N"

            if cell_walls & 2 == 0 and (x + 1, y) not in visited:
                path.append((x + 1, y))
                visited.add((x + 1, y))
                cx, cy = current_cell
                parent[(x + 1, y)] = (cx, cy)
                dirct[(x + 1, y)] = "E"

            if cell_walls & 4 == 0 and (x, y + 1) not in visited:
                path.append((x, y + 1))
                visited.add((x, y + 1))
                cx, cy = current_cell
                parent[(x, y + 1)] = (cx, cy)
                dirct[(x, y + 1)] = "S"

            if cell_walls & 8 == 0 and (x - 1, y) not in visited:
                path.append((x - 1, y))
                visited.add((x - 1, y))
                cx, cy = current_cell
                parent[(x - 1, y)] = (cx, cy)
                dirct[(x - 1, y)] = "W"

    # here now we have to go back to the start
    cx, cy = end
    the_path: list[tuple[int, int]] = [(cx, cy)]
    dct: list[str] = []

    # ress = [dirct[the_path[-1]]]
    while start not in the_path:
        the_path.append(parent[the_path[-1]])
        if start not in the_path:
            dct.append(dirct[the_path[-1]])

    the_path.reverse()
    dct.reverse()

    return [the_path, dct]
