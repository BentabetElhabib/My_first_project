from fastapi import APIRouter ,Depends ,HTTPException ,status
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import session
from .. import schemas,database,models ,utils,oauth2



router = APIRouter()

router.post("/login")
def  login (info : OAuth2PasswordRequestForm=Depends() , db : session = Depends (database.get_db)) :

    user = db.query(models.user).filter(models.user.email == info.username).first()

    if not user :
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="wrong email")
    
    if not utils.verify(info.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="wrong password")
    
    access_token = oauth2.create_token(data={"user_id ": user.id})
    
    return{"access token" : access_token ,"token type" :"bearer"}
    