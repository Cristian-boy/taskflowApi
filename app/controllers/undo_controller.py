from fastapi import APIRouter, HTTPException, status
from app.models.action import CreateActionRequest
from app.services.undo_service import UndoService

def build_undo_router(service: UndoService) -> APIRouter:
    router = APIRouter(prefix="/undo")

    @router.post("", status_code=status.HTTP_201_CREATED)
    def push_action(body: CreateActionRequest):
        return service.push_action(body.message)

    @router.get("/peek")
    def peek_action():
        action = service.peek_action()
        if not action:
            raise HTTPException(status_code=404, detail="No actions")
        return action

    @router.delete("", status_code=status.HTTP_200_OK)
    def pop_action():
        action = service.pop_action()
        if not action:
            raise HTTPException(status_code=404, detail="No actions")
        return action

    return router
