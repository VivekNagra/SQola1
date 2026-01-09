from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from threading import Lock
from typing import Dict, List, Optional

from app.models import Task, TaskCreate, TaskStatus, TaskUpdate


@dataclass
class _TaskRecord:
    id: int
    title: str
    description: Optional[str]
    status: TaskStatus
    created_at: datetime
    updated_at: datetime


class InMemoryTaskRepository:
    """
    Simple in-memory repository to keep the project small and focused on testing.
    Thread-safe enough for basic load testing (single-process).
    """

    def __init__(self) -> None:
        self._lock = Lock()
        self._tasks: Dict[int, _TaskRecord] = {}
        self._next_id = 1

    def create(self, data: TaskCreate) -> Task:
        with self._lock:
            now = datetime.utcnow()
            task_id = self._next_id
            self._next_id += 1

            rec = _TaskRecord(
                id=task_id,
                title=data.title.strip(),
                description=(data.description.strip() if data.description else None),
                status=data.status,
                created_at=now,
                updated_at=now,
            )
            self._tasks[task_id] = rec
            return self._to_task(rec)

    def get(self, task_id: int) -> Optional[Task]:
        with self._lock:
            rec = self._tasks.get(task_id)
            return self._to_task(rec) if rec else None

    def list(self) -> List[Task]:
        with self._lock:
            return [self._to_task(rec) for rec in sorted(self._tasks.values(), key=lambda r: r.id)]

    def update(self, task_id: int, data: TaskUpdate) -> Optional[Task]:
        with self._lock:
            rec = self._tasks.get(task_id)
            if not rec:
                return None

            if data.title is not None:
                rec.title = data.title.strip()

            if data.description is not None:
                rec.description = data.description.strip()

            if data.status is not None:
                rec.status = data.status

            rec.updated_at = datetime.utcnow()
            return self._to_task(rec)

    def delete(self, task_id: int) -> bool:
        with self._lock:
            return self._tasks.pop(task_id, None) is not None

    def clear(self) -> None:
        """Convenience for tests."""
        with self._lock:
            self._tasks.clear()
            self._next_id = 1

    @staticmethod
    def _to_task(rec: _TaskRecord) -> Task:
        return Task(
            id=rec.id,
            title=rec.title,
            description=rec.description,
            status=rec.status,
            created_at=rec.created_at,
            updated_at=rec.updated_at,
        )
