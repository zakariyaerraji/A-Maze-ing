import random
from typing import Optional, List


class Generat_Maze:

    def __init__(
        self,
        width: int,
        height: int,
        entry: list[int],
        exit_: list[int],
        perfect: bool,
        seed: Optional[int] = None,
    ) -> None:

        self.width: int = width
        self.height: int = height
        self.entry: list[int] = entry
        self.exit_: list[int] = exit_
        self.perfect: bool = perfect
        self.output_file: str = "output.txt"
        self.visited: set[tuple[int, int]] = set()
        self.grid: list[list[int]] = []

        if seed is not None:
            random.seed(seed)

        self._generate_grid()

    # Grid initialisation
    def _generate_grid(self) -> None:
        grid: List[List[int]] = []
        for i in range(self.height):
            row: List[int] = []
            for x in range(self.width):
                # here we generate the 42 inside the maze
                if self.check_for_42(x, i):
                    self.set_visited(x, i)

                # normal grid
                row += [15]
            grid += [row]
        self.grid = grid

    def set_visited(self, x: int, y: int) -> None:

        self.visited.add((x, y))

    def check_if_visited(self, x: int, y: int) -> bool:

        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return False
        return (x, y) not in self.visited

    # '42' pattern
    def check_for_42(self, x: int, y: int) -> bool:

        if self.width < 9 or self.height < 7:
            return False

        cx: int = self.width // 2
        cy: int = self.height // 2

        # Top-left vertical stroke
        if y in (cy - 2, cy - 1) and x == cx - 3:
            return True
        # Horizontal crossbar of '4' and bottom of left stroke
        if y == cy and x in (cx - 3, cx - 2, cx - 1):
            return True
        # Right vertical stroke of '4' (extends above and below crossbar)
        if y in (cy - 2, cy - 1, cy, cy + 1, cy + 2) and x == cx - 1:
            return True

        # Top horizontal stroke
        if y == cy - 2 and x in (cx + 1, cx + 2, cx + 3):
            return True
        # Top-right vertical
        if y == cy - 1 and x == cx + 3:
            return True
        # Middle horizontal stroke
        if y == cy and x in (cx + 1, cx + 2, cx + 3):
            return True
        # Bottom-left vertical
        if y == cy + 1 and x == cx + 1:
            return True
        # Bottom horizontal stroke
        if y == cy + 2 and x in (cx + 1, cx + 2, cx + 3):
            return True

        return False

    # Maze carving — randomised DFS (recursive backtracker)
    def carve(self) -> None:

        ex, ey = self.entry[0], self.entry[1]
        self.set_visited(ex, ey)
        stack: list[tuple[int, int]] = [(ex, ey)]

        while stack:
            x, y = stack[-1]
            neighbors: list[tuple[int, int, str]] = []

            if self.check_if_visited(x, y - 1):
                neighbors.append((x, y - 1, 'N'))
            if self.check_if_visited(x + 1, y):
                neighbors.append((x + 1, y, 'E'))
            if self.check_if_visited(x, y + 1):
                neighbors.append((x, y + 1, 'S'))
            if self.check_if_visited(x - 1, y):
                neighbors.append((x - 1, y, 'W'))

            if neighbors:
                nx, ny, direction = random.choice(neighbors)
                stack.append((nx, ny))
                self.set_visited(nx, ny)
                self.remove_wall(x, y, nx, ny, direction)
            else:
                stack.pop()

        if not self.perfect:
            self.add_extra_passages()

    def remove_wall(
        self,
        x: int,
        y: int,
        nx: int,
        ny: int,
        direction: str,
    ) -> None:

        if direction == 'N':
            ''' clear North on current  (bit 0)
                clear South on neighbour (bit 2)'''
            self.grid[y][x] &= ~1
            self.grid[ny][nx] &= ~4
        elif direction == 'E':
            ''' clear East on current   (bit 1)
                clear West on neighbour (bit 3)'''
            self.grid[y][x] &= ~2
            self.grid[ny][nx] &= ~8
        elif direction == 'S':
            ''' clear South on current  (bit 2)
                clear North on neighbour (bit 0)'''
            self.grid[y][x] &= ~4
            self.grid[ny][nx] &= ~1
        elif direction == 'W':
            ''' clear West on current   (bit 3)
                clear East on neighbour (bit 1) '''
            self.grid[y][x] &= ~8
            self.grid[ny][nx] &= ~2

    def add_extra_passages(self) -> None:
        """ Add extra passages to create loops in a non-perfect maze.
             Randomly removes walls between adjacent cells to create
             multiple paths between entry and exit. Skips cells that
             are part of the '42' pattern."""
        target: int = max(1, (self.width * self.height) // 7)
        removed: int = 0
        attempts: int = 0
        max_attempts: int = target * 20

        while removed < target and attempts < max_attempts:
            attempts += 1
            x: int = random.randint(0, self.width - 2)
            y: int = random.randint(0, self.height - 1)

            if self.check_for_42(x, y) or self.check_for_42(x + 1, y):
                continue
            # Only remove if East wall is still closed
            if self.grid[y][x] & 2:
                self.remove_wall(x, y, x + 1, y, 'E')
                removed += 1

    def cell_to_hex(self) -> None:
        with open("output.txt", "w") as f:
            for col in self.grid:
                for row in col:
                    print(format(row, 'X'), end="", file=f)
                print("", file=f)
            print(f"\n{self.entry[0]},{self.entry[1]}", file=f)
            print(f"{self.exit_[0]},{self.exit_[1]}", file=f)
