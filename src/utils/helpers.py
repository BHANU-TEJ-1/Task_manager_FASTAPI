from fastapi import Request, status,HTTPException,Depends
from sqlalchemy.orm import Session
from src.utils.settings import settings
from src.users.models import UserModel
from jose import jwt, JWTError
from src.utils.db import get_db

def is_authenticated(request:Request,db:Session=Depends(get_db)):
    try:   
        token=request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="un authorized")
        token= token.split(" ")[-1]
        data = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        #noew we have 2things here 1. to check userid if in database and 2. to check exp_time
        user_id=data.get("id")
        
        user=db.query(UserModel).filter(UserModel.id==user_id).first()
        if not user:  #user not found in database
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="unauthorized")
        
        return user
    except JWTError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="unauthorized")