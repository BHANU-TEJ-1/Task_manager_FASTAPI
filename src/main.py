from fastapi import FastAPI
from src.utils.db import Base, engine
from src.tasks.models import Taskmodel
#importing the task router, user router
from src.tasks.router import task_routes
from src.users.router import user_routes
   
#connect to the database
Base.metadata.create_all(engine)
app = FastAPI(title="TASK MANAGEMENT APP")

app.include_router(task_routes)  #including the taskrouter into fastapi app
app.include_router(user_routes)  #include the userrouter into fastapi app