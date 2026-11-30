import pytest
from src.ai.fsm import GuardFSM, State
from src.ai.perception import Perception
from src.ai.behavior_tree import Sequence, Selector, Condition, Action, NodeStatus


# --- FSM Tests (4 теста) ---
def test_full_chase_cycle():
    g = GuardFSM()
    for trigger in ["see_player", "confirm", "in_range", "out_of_range"]:
        assert g.fire(trigger), f"Переход по {trigger} из {g.state} не сработал"
    assert g.state == State.SEARCH
    assert len(g.history) == 4


def test_fsm_invalid_transition():
    g = GuardFSM()
    assert not g.fire("in_range")
    assert g.state == State.PATROL


def test_fsm_search_timeout_to_return():
    g = GuardFSM()
    g.fire("see_player")
    g.fire("confirm")
    g.fire("lost")
    assert g.state == State.SEARCH
    assert g.fire("timeout")
    assert g.state == State.RETURN


def test_fsm_alert_timer_reset_on_chase():
    g = GuardFSM()
    g.fire("see_player")
    g.alert_timer = 2.5
    g.fire("confirm")
    assert g.state == State.CHASE
    assert g.alert_timer == 0.0, "Таймер Alert должен сбрасываться при переходе в Chase"


# --- Perception Tests (4 теста) ---
def test_perception_direct_sight():
    p = Perception(fov_deg=60.0, max_dist=10.0)
    assert p.can_see((0, 0), 0.0, (5, 0))


def test_perception_field_of_view_boundary():
    p = Perception(fov_deg=60.0, max_dist=10.0)
    assert p.can_see((0, 0), 0.0, (8.66, 4.9))
    assert not p.can_see((0, 0), 0.0, (8.0, 5.5))


def test_perception_distance_limit():
    p = Perception(fov_deg=60.0, max_dist=5.0)
    assert not p.can_see((0, 0), 0.0, (6, 0))


def test_perception_wall_occlusion():
    p = Perception(fov_deg=60.0, max_dist=10.0)
    grid = [[0] * 10 for _ in range(10)]
    grid[0][2] = 1
    assert not p.can_see((0, 0), 0.0, (4, 0), grid=grid)


# --- Behavior Tree Tests (3 теста) ---
def test_bt_sequence_success():
    seq = Sequence([
        Condition(lambda bb: bb.get("hp", 0) > 20),
        Action(lambda bb: NodeStatus.SUCCESS)
    ])
    assert seq.tick({"hp": 50}) == NodeStatus.SUCCESS
    assert seq.tick({"hp": 10}) == NodeStatus.FAILURE


def test_bt_selector_fallback():
    sel = Selector([
        Condition(lambda bb: bb.get("has_ammo", False)),
        Action(lambda bb: NodeStatus.SUCCESS)
    ])
    assert sel.tick({"has_ammo": False}) == NodeStatus.SUCCESS


def test_bt_nested_evaluation():
    tree = Selector([
        Sequence([
            Condition(lambda bb: bb.get("enemy_visible")),
            Action(lambda bb: NodeStatus.SUCCESS)
        ]),
        Action(lambda bb: NodeStatus.RUNNING)
    ])
    assert tree.tick({"enemy_visible": True}) == NodeStatus.SUCCESS
    assert tree.tick({"enemy_visible": False}) == NodeStatus.RUNNING
