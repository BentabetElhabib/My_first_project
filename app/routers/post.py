from fastapi import FastAPI , Response ,status,HTTPException,Depends ,APIRouter
from sqlalchemy.orm import session 
from typing import List
from .. import schemas ,models,oauth2
from ..database import get_db

router =APIRouter(
     prefix="/posts",#this used to delete (pour eviter) repetetion in the paths wich are the same
     tags=["posts"]#this used to groupe requests into categories
)   


@router.get("/" , response_model=List[schemas.post])
def get_posts(db: session = Depends (get_db),current_user:int =Depends(oauth2.get_current_user)):
#     cursor.execute("""select * from posts """)
#     posts = cursor.fetchall()
    new_post = db.query(models.post).all()

    return new_post

@router.post("/createposts", status_code=status.HTTP_201_CREATED , response_model= schemas.post)
def create_posts(post : schemas.Item ,db: session = Depends (get_db),current_user:int =Depends(oauth2.get_current_user)):
     #  cursor.execute("""insert into posts (title , content) valeus (%s,%s) rturning * """ ,
     #                 (post.title , post.content) )
      
     #  new_post = cursor.fetchone()
     #  conn.commit() #this instruction save the data to the database
      new_post = models.post(user_id = current_user.id ,**post.dict())#**post.dict() is the same us (title = post.title , content = post.content , pub = post.pub)
      db.add(new_post)#this instruction add the new post to the database
      db.commit()#this instruction save the new_post to the database
      db.refresh(new_post)#this instruction return the new_post after create it in the database with all the fields 
      return  new_post

@router.get("/{id}" ,response_model=schemas.post)
def get_post (id : int ,db: session = Depends (get_db),current_user:int =Depends(oauth2.get_current_user)) :
     #post = find_post(id)
     post = db.query(models.post).filter(models.post.id == id).first()#first() used for get the first post wich has the Specific field (id)
     if not post : 
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f"Post with id {id} was not found")
     
     return  post

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT) 
def delete_post (id :int , db: session = Depends (get_db),current_user:int =Depends(oauth2.get_current_user)):
     #index= find_index_post(id)
     post_to_delete= db.query(models.post).filter(models.post.id == id).first()
     if post_to_delete == None :
           raise HTTPException (status_code=status.HTTP_404_NOT_FOUND, detail=f"the post {id} doesn't exist")
     #my_posts.pop(index)
     if post_to_delete.user_id !=current_user.id :
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                              detail="Not authorized to perform requested action")
     
     post_to_delete.delete(synchronize_session=False)
     db.commit()
     return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}" , response_model=schemas.post)
def update_post (id:int , post :schemas.Item , db: session = Depends (get_db),current_user:int =Depends(oauth2.get_current_user)):
    #index = find_index_post(id)
    post_query= db.query(models.post).filter(models.post.id ==id)
    post_to_update = post_query.first()
    if post_to_update == None :
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"the post {id}doesn't exist")
    
    if post_to_update.user_id !=current_user.id :
          raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                              detail="Not authorized to perform requested action")
    
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()
    return {"the updating post " : post_query.first()}