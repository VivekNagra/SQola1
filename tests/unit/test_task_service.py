from __future__ import annotations

import pytest
from fastapi import HTTPException

from app.models import TaskCreate, TaskStatus, TaskUpdate
from app.repositories.task_repository import InMemoryTaskRepository
from app.services.task_service import TaskService


def test_create_task_success() -> None:
    repo = InMemoryTaskRepository()
    svc = TaskService(repo)

    created = svc.create_task(TaskCreate(title="  Buy milk  ", description="  2 liters  ", status=TaskStatus.todo))
    assert created.id == 1
    assert created.title == "Buy milk"
    assert created.description == "2 liters"
    assert created.status == TaskStatus.todo


def test_create_task_rejects_whitespace_title() -> None:
    repo = InMemoryTaskRepository()
    svc = TaskService(repo)

    with pytest.raises(HTTPException) as ex:
        svc.create_task(TaskCreate(title="   "))

    assert ex.value.status_code == 422


def test_get_task_not_found_raises_404() -> None:
    repo = InMemoryTaskRepository()
    svc = TaskService(repo)

    with pytest.raises(HTTPException) as ex:
        svc.get_task(999)

    assert ex.value.status_code == 404


def test_update_rejects_empty_title() -> None:
    repo = InMemoryTaskRepository()
    svc = TaskService(repo)
    created = svc.create_task(TaskCreate(title="Initial"))

    with pytest.raises(HTTPException) as ex:
        svc.update_task(created.id, TaskUpdate(title="   "))

    assert ex.value.status_code == 422


def test_delete_not_found_raises_404() -> None:
    repo = InMemoryTaskRepository()
    svc = TaskService(repo)

    with pytest.raises(HTTPException) as ex:
        svc.delete_task(123)

    assert ex.value.status_code == 404
