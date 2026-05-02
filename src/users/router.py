from fastapi import APIRouter,Depends,status,Request
from src.users import controller
from src.utils.db import get_db
from sqlalchemy.orm import Session
from src.users.dtos import UserSchema,LoginSchema
from src.users.dtos import UserResponse
from src.utils import helpers

user_routes=APIRouter(prefix="/user")

@user_routes.post("/register",status_code=status.HTTP_201_CREATED,response_model=UserResponse)
def create_user(body:UserSchema,db:Session=Depends(get_db)):
    return controller.register(body,db)

@user_routes.post("/login",status_code=status.HTTP_202_ACCEPTED)
def login_user(body:LoginSchema,db:Session=Depends(get_db)):
    return controller.login_user(body,db)

@user_routes.get("/is_auth",status_code=status.HTTP_200_OK,response_model=UserResponse)
def is_auth(request:Request,db:Session=Depends(get_db)):
    return helpers.is_authenticated(request,db)