import sys
from mazegen.maze import maze
try:
    maze(sys.argv[1])
except IndexError:
    print("Usage: python3 main.py <config_file>")
