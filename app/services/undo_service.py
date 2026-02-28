from app.models.action import Action
from app.repositories.undo_repository import UndoRepository

class UndoService:
    def __init__(self, repo: UndoRepository):
        self.repo = repo

    def push_action(self, message: str) -> Action:
        action = Action(message=message)
        return self.repo.push(action)

    def pop_action(self):
        return self.repo.pop()

    def peek_action(self):
        return self.repo.peek()
