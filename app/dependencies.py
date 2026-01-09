from __future__ import annotations

from app.repositories.task_repository import InMemoryTaskRepository
from app.services.task_service import TaskService

# "Singleton" repo for runtime (in-memory app state)
_repo = InMemoryTaskRepository()


def get_repo() -> InMemoryTaskRepository:
    return _repo


def get_task_service() -> TaskService:
    return TaskService(get_repo())
