from fastapi import APIRouter, Depends, HTTPException, Path
from TodoApp.models import Todos,Users
from TodoApp.database import sessionlocal
from typing import Annotated
from sqlalchemy.orm import Session
from starlette import status
from pydantic import BaseModel, Field
from TodoApp.routers.auth import get_current_user,bcrypt_context



router = APIRouter(
    prefix='/users',
    tags=['users']
)

class UpdatePasswordRequest(BaseModel):
    password: str
    new_password:str = Field(min_length=8)

def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/",status_code=status.HTTP_200_OK)
async def read_user(db: db_dependency, user: user_dependency):
    if user is None:
        raise HTTPException(status_code=404, detail='user doesnt exist')
    return db.query(Users).filter(Users.id==user.get('id')).first()

@router.patch("/changepass/{user_id}",status_code=status.HTTP_200_OK)
async def update_user_password(db: db_dependency, user: user_dependency, user_request:UpdatePasswordRequest,user_id:int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=404, detail='user not authorised')
    user_model = db.query(Users).filter(Users.id==user_id).first()
    if user_model is None:
        raise HTTPException(status_code=404, detail='user doesnt exist')
    if not bcrypt_context.verify(user_request.password,user_model.hashed_password):
        raise HTTPException(status_code=401, detail='password doesnt match')
    user_model.hashed_password=bcrypt_context.hash(user_request.new_password)
    db.add(user_model)
    db.commit()