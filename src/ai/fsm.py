from enum import Enum, auto


class State(Enum):
    PATROL = auto()
    ALERT = auto()
    CHASE = auto()
    SEARCH = auto()
    RETURN = auto()


class GuardFSM:
    def __init__(self):
        self.state = State.PATROL
        self.history = []
        self.alert_timer = 0.0

    def fire(self, trigger: str) -> bool:
        transitions = {
            State.PATROL: {"see_player": State.ALERT},
            State.ALERT: {"confirm": State.CHASE, "lost": State.PATROL},
            State.CHASE: {"in_range": State.CHASE, "out_of_range": State.SEARCH, "lost": State.SEARCH},
            State.SEARCH: {"timeout": State.RETURN, "see_player": State.CHASE},
            State.RETURN: {"at_base": State.PATROL, "see_player": State.ALERT},
        }

        current_transitions = transitions.get(self.state, {})
        if trigger in current_transitions:
            self.state = current_transitions[trigger]
            self.history.append((trigger, self.state))
            if self.state == State.CHASE:
                self.alert_timer = 0.0  # Сброс таймера при входе в погоню
            return True
        return False

    def update(self, dt: float):
        if self.state == State.ALERT:
            self.alert_timer += dt
            if self.alert_timer > 3.0:
                self.fire("lost")