from sqlalchemy import Column,Integer,String,Boolean, TIMESTAMP,text,ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import null
from .database import base

class post (base) :
    __tablename__="posts"
    id = Column(Integer,primary_key =True ,nullable =False )
    title = Column(String,nullable=True)
    content = Column(String,nullable=True)
    pub = Column(Boolean,server_default=text("True"))
    created_at= Column(TIMESTAMP(timezone=True),nullable=True , server_default=text('now()'))
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    owner = relationship("user")


class user (base):
    __tablename__="users"
    id = Column(Integer,primary_key =True ,nullable =False )
    email = Column(String , nullable=True ,unique=True)
    password = Column(String , nullable=True )
    created_at= Column(TIMESTAMP(timezone=True),nullable=True , server_default=text('now()'))

class vote (base):
    __tablename__="votes"
    user_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
    post_id = Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True)