class NodeStatus:
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    RUNNING = "RUNNING"


class Selector:
    def __init__(self, children):
        self.children = children

    def tick(self, blackboard: dict):
        for child in self.children:
            status = child.tick(blackboard)
            if status != NodeStatus.FAILURE:
                return status
        return NodeStatus.FAILURE


class Sequence:
    def __init__(self, children):
        self.children = children

    def tick(self, blackboard: dict):
        for child in self.children:
            status = child.tick(blackboard)
            if status != NodeStatus.SUCCESS:
                return status
        return NodeStatus.SUCCESS


class Condition:
    def __init__(self, predicate):
        self.predicate = predicate

    def tick(self, blackboard: dict):
        return NodeStatus.SUCCESS if self.predicate(blackboard) else NodeStatus.FAILURE


class Action:
    def __init__(self, action_fn):
        self.action_fn = action_fn

    def tick(self, blackboard: dict):
        return self.action_fn(blackboard)