from fastapi import FastAPI
from app.repositories.backlog_repository import BacklogRepository
from app.repositories.undo_repository import UndoRepository
from app.repositories.queue_repository import QueueRepository

from app.services.backlog_service import BacklogService
from app.services.undo_service import UndoService
from app.services.queue_service import QueueService

from app.controllers.backlog_controller import build_backlog_router
from app.controllers.undo_controller import build_undo_router
from app.controllers.queue_controller import build_queue_router

def create_app() -> FastAPI:
    app = FastAPI(title="TaskFlow API", version="1.0.0")

    backlog_repo = BacklogRepository()
    undo_repo = UndoRepository()
    queue_repo = QueueRepository()

    backlog_service = BacklogService(backlog_repo)
    undo_service = UndoService(undo_repo)
    queue_service = QueueService(queue_repo, backlog_repo)

    app.include_router(build_backlog_router(backlog_service))
    app.include_router(build_undo_router(undo_service))
    app.include_router(build_queue_router(queue_service))

    return app

app = create_app()
