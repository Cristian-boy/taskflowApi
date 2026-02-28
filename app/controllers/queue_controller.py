from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from app.services.queue_service import QueueService

class EnqueueRequest(BaseModel):
    taskId: str

def build_queue_router(service: QueueService) -> APIRouter:
    router = APIRouter(prefix="/queue")

    @router.post("", status_code=status.HTTP_201_CREATED)
    def enqueue_task(body: EnqueueRequest):
        return service.enqueue_by_task_id(body.taskId)

    @router.get("/next")
    def next_task():
        task = service.next_task()
        if not task:
            raise HTTPException(status_code=404, detail="Queue empty")
        return task

    @router.delete("", status_code=status.HTTP_200_OK)
    def dequeue_task():
        task = service.process_next()
        if not task:
            raise HTTPException(status_code=404, detail="Queue empty")
        return task

    return router
