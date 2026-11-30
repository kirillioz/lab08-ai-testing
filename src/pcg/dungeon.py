from collections import deque
import random


class DungeonGenerator:
    def __init__(self, width: int = 20, height: int = 20, wall_prob: float = 0.25):
        self.width = width
        self.height = height
        self.wall_prob = wall_prob

    def generate(self, seed: int):
        rng = random.Random(seed)
        grid = [[1 if rng.random() < self.wall_prob else 0 for _ in range(self.width)] for _ in range(self.height)]
        
        start = (1, 1)
        finish = (self.width - 2, self.height - 2)
        grid[start[1]][start[0]] = 0
        grid[finish[1]][finish[0]] = 0

        # Гарантия проходимости: пробиваем коридор, если заблокировано
        if not self.is_solvable(grid, start, finish):
            cx, cy = start
            fx, fy = finish
            while (cx, cy) != (fx, fy):
                grid[cy][cx] = 0
                if cx < fx:
                    cx += 1
                elif cy < fy:
                    cy += 1
            grid[fy][fx] = 0

        return grid, start, finish

    @staticmethod
    def is_solvable(grid, start, finish):
        q = deque([start])
        visited = {start}
        h, w = len(grid), len(grid[0])

        while q:
            x, y = q.popleft()
            if (x, y) == finish:
                return True
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and grid[ny][nx] == 0:
                    if (nx, ny) not in visited:
                        visited.add((nx, ny))
                        q.append((nx, ny))
        return False
