from .generatpath import the_mouse
from .generator import Generat_Maze as Maze
from typing import Any


def display(maze: Maze, show_path: bool, maze_color: str, path_color: str) -> None: # noqa
    grid: list[list[int]] = maze.grid
    height: int = maze.height
    width: int = maze.width
    start: list[int] = maze.entry
    end: list[int] = maze.exit_
    mouse: list[Any] = []

    directions: list[Any] = []
    if show_path:
        ress = the_mouse(maze)
        directions = ress[1]
        mouse = ress[0]

    for i in range(height):
        for x in range(width):
            #  for +---
            if maze.check_for_42(x, i):
                #       check if == 42
                print("\033[47m   \033[0m", end="")
            elif grid[i][x] & 1:
                print(f"{maze_color}   \033[0m", end="")
            else:
                print(f"{maze_color}  \033[0m ", end="")
        print(f"{maze_color}  \033[0m")

        for x in range(width):
            sande = " "
            if (x, i) == (start[0], start[1]):
                sande = "\033[42mE\033[0m"
            elif (x, i) == (end[0], end[1]):
                sande = "\033[42mX\033[0m"

            #   for |
            #       check if == 42
            if maze.check_for_42(x, i):
                print("\033[47m   \033[0m", end="")
            elif grid[i][x] & 8:
                if (x, i) in mouse:
                    print(
                        f"{maze_color}  \033[0m{path_color}{sande}\033[0m",
                        end="",
                    )
                else:
                    print(f"{maze_color}  \033[0m{sande}", end="")
            else:
                if (x, i) in mouse:
                    print(f"  {path_color}{sande}\033[0m", end="")

                else:
                    print(f"  {sande}", end="")
        print(f"{maze_color}  \033[0m")

    for x in range(width):
        ''' for the last row +--- '''
        print(f"{maze_color}   \033[0m", end="")
    print(f"{maze_color}  \033[0m")

    # here we print the output.txt
    maze.cell_to_hex()
    with open(maze.output_file, "a") as f:
        directions = the_mouse(maze)[1]
        for i in directions:
            print(f"{i}", end="", file=f)
