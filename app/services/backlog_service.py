from app.models.task import Task
from app.repositories.backlog_repository import BacklogRepository

class BacklogService:
    def __init__(self, repo: BacklogRepository):
        self.repo = repo

    def create_task(self, title: str) -> Task:
        task = Task(title=title)
        return self.repo.add_last(task)

    def list_tasks(self):
        return self.repo.list_all()

    def get_task(self, task_id: str):
        return self.repo.find_by_id(task_id)

    def delete_task(self, task_id: str):
        return self.repo.delete_by_id(task_id)
