from fastapi import FastAPI , Response ,status,HTTPException,Depends ,APIRouter
from sqlalchemy.orm import session 
from .. import schemas,utils ,models 
from ..database import get_db

router =APIRouter(
     prefix="/users",
     tags=["users"]
)

@router.post('/' , status_code=status.HTTP_201_CREATED ,response_model=schemas.user)
def createUser (user :schemas.CreateUser , db: session = Depends (get_db)):
     hashed_password= utils.hash(user.password)
     user.password=hashed_password
     new_user = models.user(**user.dict())
     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     return new_user

@router.get("/{id}" ,response_model=schemas.user )
def get_user (id :int ,db : session = Depends(get_db)) :
     user = db.query(models.user).filter(models.user.id == id).first()
     if not user :
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail="user with id{id} doesn't exist ")
     return user