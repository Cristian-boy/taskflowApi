from fastapi import HTTPException
from app.models.task import Task
from app.repositories.queue_repository import QueueRepository
from app.repositories.backlog_repository import BacklogRepository

class QueueService:
    def __init__(self, queue_repo: QueueRepository, backlog_repo: BacklogRepository):
        self.queue_repo = queue_repo
        self.backlog_repo = backlog_repo

    def enqueue_by_task_id(self, task_id: str) -> Task:
        task = self.backlog_repo.find_by_id(task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return self.queue_repo.enqueue(task)

    def next_task(self):
        return self.queue_repo.peek()

    def process_next(self):
        return self.queue_repo.dequeue()
