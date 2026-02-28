from typing import List, Optional
from app.models.action import Action

class UndoRepository:
    def __init__(self):
        self._stack: List[Action] = []

    def push(self, action: Action) -> Action:
        self._stack.append(action)
        return action

    def pop(self) -> Optional[Action]:
        if not self._stack:
            return None
        return self._stack.pop()

    def peek(self) -> Optional[Action]:
        if not self._stack:
            return None
        return self._stack[-1]
