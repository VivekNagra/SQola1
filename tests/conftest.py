from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pytest
from fastapi.testclient import TestClient

from app.dependencies import get_repo, get_task_service
from app.main import app
from app.repositories.task_repository import InMemoryTaskRepository
from app.services.task_service import TaskService




@pytest.fixture()
def repo() -> InMemoryTaskRepository:
    return InMemoryTaskRepository()


@pytest.fixture()
def client(repo: InMemoryTaskRepository) -> TestClient:
    # Override dependencies for this test
    def _get_repo_override() -> InMemoryTaskRepository:
        return repo

    def _get_service_override() -> TaskService:
        return TaskService(repo)

    app.dependency_overrides[get_repo] = _get_repo_override
    app.dependency_overrides[get_task_service] = _get_service_override

    with TestClient(app) as c:
        yield c

    app.dependency_overrides.clear()
