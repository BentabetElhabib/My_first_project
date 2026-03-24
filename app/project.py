from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware

import psycopg2

from . import models 
from .database import engine 
from .routers import post , user,auth,vote


# models.base.metadata.create_all(bind= engine)   {this line used to create tables by sqlalchemy}
app = FastAPI()

origins=["*"] #this is a list of URLs wich can talk to our API
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
     
#while True :  
# try :
#   conn = psycopg2.connect(host='localhost',database='project', user='postgres'
#                           ,password='azerty', cursor_factory=RealDictCursor,options='-c client_encoding=UTF8' \
#                )
#   conn.set_client_encoding('UTF8')
#   print ("you are succesfully connected")
#   cursor=conn.cursor()
#   #break
# except Exception as error :
#   print ('connection failed , error :', error)

# my_posts = [{"title" : "title 1" , "content":"content 1" , "ID":1 } 
#             , {"title" : "title 2" , "content":"content 2" , "ID":2 }]

# def find_post (id) :
#      for p in my_posts :
#           if p["ID"] == id :
#                return p
          
# def find_index_post (id) :
#      for i ,p in enumerate(my_posts) :
#           if p["ID"] == id :
#                return i
          

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
async def root():
    return {"message": "Hello World!!"}






