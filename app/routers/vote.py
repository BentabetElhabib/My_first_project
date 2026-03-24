from fastapi import FastAPI , Response ,status,HTTPException,Depends ,APIRouter
from sqlalchemy.orm import session
from .. import schemas ,database,oauth2,models
router = APIRouter(
    prefix="/vote",
    tags=['votes']
)

router.post("/" , status_code=status.HTTP_201_CREATED)
def vote (vote : schemas.Vote ,db : session = Depends(database.get_db),user : int=Depends(oauth2.get_current_user)):
     query=db.query(models.post).filter(models.post.id==vote.post_id).first()
     if not query :
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post {vote.post_id} doesn't existe")
     query=db.query(models.vote).filter(models.post.id==vote.post_id,models.user.id==user.id)
     post=query.first()
     if vote.direction ==1 :
          if post :
               raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user {user.id} already liked this post")
          new_vote = models.vote(user_id=user.id , post_id=vote.post_id)
          db.add(new_vote)
          db.commit()
          return {"message" : "new like added"}
     else :
          if not post :
               raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post {post.post_id} doesn't been liked before")
          query.delete(synchronize_session=False)
          db.commit()
          return {"message ": "like successfuly deleted"}

