from fastapi import HTTPException,Depends,status,Request
from sqlalchemy.orm import Session 
from src.users.models import UserModel
from pwdlib import PasswordHash
from src.users.dtos import UserSchema
from src.users.dtos import LoginSchema
from src.utils.db import get_db
from jose import jwt, JWTError
from src.utils.settings import settings
from datetime import datetime, timedelta
from sqlalchemy import func




#create object for password hashing
password_hash=PasswordHash.recommended()


def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password,hashed_password):
    return password_hash.verify(plain_password,hashed_password)

def register(body:UserSchema,db:Session):
    #check if name username is already present
    is_user=db.query(UserModel).filter(UserModel.username==body.username).first()
    if is_user:
        raise HTTPException(status_code=400,detail="username already existed")
    #check if email alredy present
    is_user=db.query(UserModel).filter(UserModel.email==body.email).first()
    if is_user:
        raise HTTPException(status_code=400,detail="email already existed")
    hash_password=get_password_hash(body.password)

    new_user=UserModel(
           name=body.name,
        username=body.username,
        password=hash_password,
        email=body.email
        )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

#function for userlogin
def login_user(body:LoginSchema,db:Session=Depends(get_db)):
    user = db.query(UserModel).filter(func.lower(UserModel.username) == body.username.lower().strip()).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="user not found")
    
    if not verify_password(body.password,user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="password incorrect")
    exp_time=datetime.now()+timedelta(minutes=settings.EXP_TIME)
    token=jwt.encode({"id":user.id,"exp":exp_time.timestamp()},settings.SECRET_KEY,settings.ALGORITHM)
    return {"token":token}

