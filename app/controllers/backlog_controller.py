from fastapi import APIRouter, HTTPException, status
from app.models.task import CreateTaskRequest
from app.services.backlog_service import BacklogService

def build_backlog_router(service: BacklogService) -> APIRouter:
    router = APIRouter(prefix="/backlog")

    @router.post("/tasks", status_code=status.HTTP_201_CREATED)
    def create_task(body: CreateTaskRequest):
        return service.create_task(body.title)

    @router.get("/tasks")
    def list_tasks():
        return service.list_tasks()

    @router.get("/tasks/{task_id}")
    def get_task(task_id: str):
        task = service.get_task(task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    @router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
    def delete_task(task_id: str):
        ok = service.delete_task(task_id)
        if not ok:
            raise HTTPException(status_code=404, detail="Task not found")
        return

    return router
