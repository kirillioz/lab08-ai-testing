import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from collections import defaultdict
import random
from src.pcg.dungeon import DungeonGenerator


class PlayerBot:
    def __init__(self, mode: str = "greedy"):
        self.mode = mode

    def solve(self, grid, start, finish, max_steps: int = 400):
        pos = start
        steps = 0
        stuck_count = 0
        visited_counts = defaultdict(int)
        visited_counts[pos] += 1
        path = [pos]

        while pos != finish and steps < max_steps:
            steps += 1
            x, y = pos
            neighbors = []
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] == 0:
                    neighbors.append((nx, ny))

            if not neighbors:
                stuck_count += 1
                break

            if self.mode == "greedy":
                # Манхэттенское расстояние + сильный штраф за повторное посещение клетки
                neighbors.sort(key=lambda p: (abs(p[0] - finish[0]) + abs(p[1] - finish[1])) + visited_counts[p] * 100)
                next_pos = neighbors[0]
            else:
                next_pos = random.choice(neighbors)

            # Если бот вынужден возвращаться назад — считаем застреванием
            if visited_counts[next_pos] > 0 and len(neighbors) == 1:
                stuck_count += 1

            pos = next_pos
            visited_counts[pos] += 1
            path.append(pos)

        return {
            "success": pos == finish,
            "steps": steps,
            "stuck_count": stuck_count,
            "path_length": len(path)
        }


def run_benchmark(num_seeds: int = 100):
    gen = DungeonGenerator()
    bot = PlayerBot(mode="greedy")
    total_steps = 0
    total_stuck = 0
    success_count = 0

    for seed in range(num_seeds):
        grid, start, finish = gen.generate(seed)
        res = bot.solve(grid, start, finish)
        if res["success"]:
            success_count += 1
        total_steps += res["steps"]
        total_stuck += res["stuck_count"]

    print("\n--- Результаты бота на 100 seeds ---")
    print(f"Дошёл до финиша: {success_count} / {num_seeds}")
    print(f"Среднее число шагов: {total_steps / num_seeds:.1f}")
    print(f"Застреваний на уровень: {total_stuck / num_seeds:.2f}")


if __name__ == "__main__":
    run_benchmark()
