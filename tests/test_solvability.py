import pytest
from src.pcg.dungeon import DungeonGenerator


@pytest.mark.parametrize("seed", list(range(100)))
def test_all_100_seeds_solvable(seed):
    gen = DungeonGenerator(width=20, height=20, wall_prob=0.3)
    grid, start, finish = gen.generate(seed)
    assert DungeonGenerator.is_solvable(grid, start, finish), f"Уровень с seed={seed} непроходим!"
