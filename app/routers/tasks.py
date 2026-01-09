from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, Response, status

from app.dependencies import get_task_service
from app.models import Task, TaskCreate, TaskUpdate
from app.services.task_service import TaskService

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, svc: TaskService = Depends(get_task_service)) -> Task:
    return svc.create_task(payload)


@router.get("", response_model=List[Task])
def list_tasks(svc: TaskService = Depends(get_task_service)) -> List[Task]:
    return svc.list_tasks()


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, svc: TaskService = Depends(get_task_service)) -> Task:
    return svc.get_task(task_id)


@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate, svc: TaskService = Depends(get_task_service)) -> Task:
    return svc.update_task(task_id, payload)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, svc: TaskService = Depends(get_task_service)) -> Response:
    svc.delete_task(task_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
