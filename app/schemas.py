from pydantic import BaseModel ,EmailStr
from datetime import datetime
from typing import Optional
from pydantic.types import conint

class PostBase(BaseModel):
     title : str 
     content : str
     pub : bool =True

    
class Item (PostBase) : 
    pass

class user (BaseModel):
     id : int
     email:str
     created_at: datetime
     class config:
          orm_mode=True


class post (PostBase):
     id : int
     created_at : datetime
     owner : user
     class config :
          orm_mode=True

class CreateUser (BaseModel):
     email :EmailStr
     password : str



class userLogin (BaseModel):
     email : EmailStr 
     password : str


class token (BaseModel):
     access_token :str 
     token_type :str

class token_data(BaseModel):
     id :Optional[str] =None

class Vote (BaseModel):
     post_id : int
     direction : conint(le=1)
     