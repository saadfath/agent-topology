"""
TOPO-AGENT — Memory State Manager
Stores intermediate results between tool invocations.
"""


class Memory:
    def __init__(self):
        self.state: dict = {}

    def update(self, key: str, value):
        self.state[key] = value

    def get(self, key: str, default=None):
        return self.state.get(key, default)

    def has(self, key: str) -> bool:
        return key in self.state

    def dump(self) -> dict:
        return dict(self.state)
