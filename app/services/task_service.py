from __future__ import annotations

from typing import List

from fastapi import HTTPException, status

from app.models import Task, TaskCreate, TaskUpdate
from app.repositories.task_repository import InMemoryTaskRepository


class TaskService:
    """
    Service layer: core business logic (unit test target).
    Repository is injected to keep testing clean.
    """

    def __init__(self, repo: InMemoryTaskRepository) -> None:
        self._repo = repo

    def create_task(self, data: TaskCreate) -> Task:
        # Business rule example: title cannot be only whitespace
        if not data.title or not data.title.strip():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Title must not be empty.",
            )
        return self._repo.create(data)

    def get_task(self, task_id: int) -> Task:
        task = self._repo.get(task_id)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found.")
        return task

    def list_tasks(self) -> List[Task]:
        return self._repo.list()

    def update_task(self, task_id: int, data: TaskUpdate) -> Task:
        if data.title is not None and not data.title.strip():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Title must not be empty.",
            )

        updated = self._repo.update(task_id, data)
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found.")
        return updated

    def delete_task(self, task_id: int) -> None:
        ok = self._repo.delete(task_id)
        if not ok:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found.")
