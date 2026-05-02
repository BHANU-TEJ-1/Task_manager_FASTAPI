from fastapi import APIRouter,Depends,status
from src.tasks import controller
from src.tasks.dtos import TaskSchema,TaskResponseSchema
from src.utils.db import get_db
from sqlalchemy.orm import Session
from typing import List
from src.utils.helpers import is_authenticated
from src.users.models import UserModel
task_routes = APIRouter(prefix="/tasks")

@task_routes.post("/create", response_model=TaskResponseSchema, status_code=201)
def create_task(body: TaskSchema,db: Session = Depends(get_db),user: UserModel = Depends(is_authenticated)):
    print(user)
    return controller.create_task(body, db, user)


@task_routes.get("/get_tasks", response_model=List[TaskResponseSchema])
def get_tasks(db: Session = Depends(get_db),user: UserModel = Depends(is_authenticated)):
    return controller.get_task(db,user)


@task_routes.get("/{task_id}", response_model=TaskResponseSchema)
def get_specific_task(
    task_id: int,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    return controller.get_specific_task(db, task_id, user)


@task_routes.put("/{task_id}")
def update_task(
    task_id: int,
    body: TaskSchema,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    return controller.update_task(body, task_id, db, user)


@task_routes.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    return controller.delete_task(task_id, db, user)