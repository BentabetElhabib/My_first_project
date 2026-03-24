from passlib.context import CryptContext

pwd_contex= CryptContext(schemes=["bcrypt"] , deprecated="auto")

def hash(password :str) :
    return pwd_contex.hash(password)

def verify (password ,hashed_password):
    return pwd_contex.verify(password,hashed_password)