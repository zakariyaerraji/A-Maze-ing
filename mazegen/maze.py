from .parser import parser, ParserError
from .display import display
import random
import os
import sys


def maze(config_file: str) -> None:
    try:
        maze = parser(config_file)
    except ParserError as e:
        print(ParserError(f"ERROR:  {e}"))
        sys.exit(1)

    inp = "0"
    colors = ["\033[41m", "\033[44m", "\033[45m", "\033[46m"]
    maze_color = random.choice(colors)
    path_color = random.choice(colors)
    while (path_color == maze_color):
        path_color = random.choice(colors)

    display(maze, False, maze_color, path_color)
    print("=== A-Maze-ing ===")
    print("1. Re-generate a new maze")
    print("2. Show/Hide path")
    print("3. Change colors")
    print("4. Quit")
    inp = input("Choice (1-4):")
    if inp == "2":
        pathdis = "2"
    else:
        pathdis = ""
    while (inp != "4"):
        os.system("clear")
        if inp == "1":
            try:
                maze = parser(sys.argv[1])
            except ParserError as e:
                raise ParserError(f"ERROR:  {e}")
            display(maze, True if pathdis == "2" else False, maze_color, path_color) # noqa
        elif inp == "2":
            if pathdis == "2":
                display(maze, True, maze_color, path_color)
            else:
                display(maze, False, maze_color, path_color)
        elif inp == "3":
            maze_color = random.choice(colors)
            path_color = random.choice(colors)
            while (path_color == maze_color):
                path_color = random.choice(colors)
                maze_color = random.choice(colors)
            display(maze, True if pathdis == "2" else False, maze_color, path_color) # noqa

        print("=== A-Maze-ing ===")
        print("1. Re-generate a new maze")
        print("2. Show/Hide path")
        print("3. Change colors")
        print("4. Quit")
        inp = input("Choice (1-4):")

        if inp == "2" and pathdis == "2":
            pathdis = "0"
        elif inp == "2":
            pathdis = "2"
