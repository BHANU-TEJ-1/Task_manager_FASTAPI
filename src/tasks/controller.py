from src.tasks.models import Taskmodel
from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from src.tasks.dtos import TaskSchema
from src.utils.helpers import is_authenticated
from src.users.models import UserModel

#method to create a new task
def create_task(body:TaskSchema, db: Session,user: UserModel):
    new_task = Taskmodel(
        title=body.title,
        description=body.description,
        is_completed=body.is_completed,
        user_id=user.id
    )

    db.add(new_task)       # add to session
    db.commit()            # save to DB
    db.refresh(new_task)   # get updated data (like id)

    return new_task

#method to get all tasks
def get_task(db:Session,user:UserModel):
    tasks=db.query(Taskmodel).filter(Taskmodel.user_id==user.id).all()
    return tasks

#method to get specific record
def get_specific_task(db: Session, task_id: int, user: UserModel):
    task = db.get(Taskmodel, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.user_id != user.id:
        raise HTTPException(status_code=401, detail="Not authorized")

    return task


#method to update a specifoc record
def update_task(body: TaskSchema, task_id: int, db: Session,user:UserModel):
    task:Taskmodel = db.get(Taskmodel, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.user_id!= user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not authorized")
    update_data = body.model_dump()

    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task

#method to delete tasks
def delete_task(task_id:int,db:Session,user:UserModel):
    task = db.get(Taskmodel, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="not authorized to delete")

    db.delete(task)
    db.commit()

    return None