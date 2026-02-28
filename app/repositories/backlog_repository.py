from typing import Optional, List
from app.models.task import Task

class _Node:
    def __init__(self, value: Task):
        self.value = value
        self.next: Optional['_Node'] = None

class BacklogRepository:
    def __init__(self):
        self.head: Optional[_Node] = None
        self.tail: Optional[_Node] = None

    def add_last(self, task: Task) -> Task:
        node = _Node(task)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        return task

    def list_all(self) -> List[Task]:
        result = []
        cur = self.head
        while cur:
            result.append(cur.value)
            cur = cur.next
        return result

    def find_by_id(self, task_id: str) -> Optional[Task]:
        cur = self.head
        while cur:
            if cur.value.id == task_id:
                return cur.value
            cur = cur.next
        return None

    def delete_by_id(self, task_id: str) -> bool:
        prev = None
        cur = self.head
        while cur:
            if cur.value.id == task_id:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                return True
            prev = cur
            cur = cur.next
        return False
