from fastapi import APIRouter
from fastapi import Depends
from app.schemas.auth_schema import userRegister
from sqlalchemy.orm import Session
from app.models.user_model import User
from sqlalchemy import or_
from fastapi.security import OAuth2PasswordRequestForm
from app.database.connection import get_db
from app.services.jwt_services import Create_token
from app.services.auth_services import hashPassword,verifyPassword
router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/user_register")
def register(senderDetails:userRegister,db:Session=Depends(get_db)):
    user = db.query(User).filter(
        or_(
            User.id == senderDetails.id,
            User.username == senderDetails.username,
            User.email == senderDetails.email
        )
    ).first()
    if user:
        return {"message":"user  already registered!!"}
    hashed_pwd=hashPassword(senderDetails.password)
    new_user=User(username=senderDetails.username,email=senderDetails.email,password=hashed_pwd)    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {"message": f"User successfully created with ID: {new_user.id}"}



@router.post("/login")
def login(senderDetails:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(User).filter(User.username==senderDetails.username).first()
    if not user:
        return {"message":"USER not Found!!!"}   
    if  not verifyPassword(senderDetails.password,user.password):
        return {"message":"Invalid password"}
    token=Create_token( data={
            "sub": user.username
        })
    return{
        "access_token":token,
        "token_type":"bearer"
    }

