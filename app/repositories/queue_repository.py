from typing import Optional
from app.models.task import Task

class _Node:
    def __init__(self, value: Task):
        self.value = value
        self.next: Optional['_Node'] = None

class QueueRepository:
    def __init__(self):
        self.front: Optional[_Node] = None
        self.rear: Optional[_Node] = None

    def enqueue(self, task: Task) -> Task:
        node = _Node(task)
        if self.rear is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node
        return task

    def dequeue(self) -> Optional[Task]:
        if self.front is None:
            return None
        node = self.front
        self.front = node.next
        if self.front is None:
            self.rear = None
        return node.value

    def peek(self) -> Optional[Task]:
        if self.front is None:
            return None
        return self.front.value
