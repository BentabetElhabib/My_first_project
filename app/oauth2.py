from jose import JWTError , jwt 
from datetime import datetime ,timedelta
from . import schemas , database , models
from fastapi import Depends ,status,HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import session
from .config import settings


ouath2_scheme =OAuth2PasswordBearer(tokenUrl="login")
secret_key = settings.secret_key
ALGORITHM= settings.algorithm
experation_time=settings.access_token_expire_minute

def create_token (data:dict):
    encode_data=data.copy()
    exp = datetime.utcnow()+timedelta(minutes=experation_time)
    encode_data.update({"exp " :exp})
    token=jwt.encode(encode_data ,secret_key ,algorithm=ALGORITHM)
    return token


def verify_token (token : str , credantials_exception) :
    try :

        payload=jwt.decode(token,secret_key,algorithms=ALGORITHM)
        id  :str = payload.get("user_id")
        if id is None :
            raise credantials_exception
        token_data = schemas.token_data(id=id)
    except JWTError :
       raise credantials_exception
    return token_data
    
def get_current_user(token:str =Depends(ouath2_scheme) , db : session=Depends(database.get_db)):

    credantials_exception =HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credantials",headers={"WWW-Authenticate":"Bearer"})
    
    token= verify_token(token ,credantials_exception)
    user=db.query(models.user).filter(models.user.id==token.id).first()
    return user

