import time
from src.pcg.dungeon import DungeonGenerator
from src.ai.fsm import GuardFSM


def test_generation_performance():
    gen = DungeonGenerator(width=20, height=20, wall_prob=0.3)
    start_time = time.perf_counter()
    iterations = 200
    for seed in range(iterations):
        gen.generate(seed)
    avg_time_ms = ((time.perf_counter() - start_time) / iterations) * 1000

    assert avg_time_ms < 50.0, f"Генерация слишком медленная: {avg_time_ms:.2f} ms > 50 ms"


def test_ai_tick_performance():
    fsm = GuardFSM()
    start_time = time.perf_counter()
    ticks = 10_000
    for _ in range(ticks):
        fsm.update(0.016)
    avg_tick_us = ((time.perf_counter() - start_time) / ticks) * 1_000_000

    assert avg_tick_us < 1000.0, f"Тик ИИ слишком долгий: {avg_tick_us:.2f} µs > 1000 µs"
