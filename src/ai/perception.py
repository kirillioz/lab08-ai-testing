import math


class Perception:
    def __init__(self, fov_deg: float = 60.0, max_dist: float = 10.0):
        self.fov_deg = fov_deg
        self.max_dist = max_dist

    def can_see(self, guard_pos: tuple, guard_facing_deg: float, target_pos: tuple, grid: list = None) -> bool:
        gx, gy = guard_pos
        tx, ty = target_pos
        dx = tx - gx
        dy = ty - gy
        dist = math.hypot(dx, dy)

        if dist > self.max_dist:
            return False

        angle_to_target = math.degrees(math.atan2(dy, dx))
        diff = abs((angle_to_target - guard_facing_deg + 180) % 360 - 180)
        if diff > (self.fov_deg / 2.0):
            return False

        if grid is not None:
            # Простейший Raycast по сетке
            steps = int(dist * 2)
            if steps > 0:
                for step in range(1, steps):
                    cx = int(gx + dx * (step / steps))
                    cy = int(gy + dy * (step / steps))
                    if 0 <= cy < len(grid) and 0 <= cx < len(grid[0]):
                        if grid[cy][cx] == 1:  # Препятствие
                            return False
        return True