from passlib.context import CryptContext
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

#hash password function
def hashPassword(password:str):
    return pwd_context.hash(password)
# verify password function
def verifyPassword(Plan_password:str,Hash_password:str):
    return pwd_context.verify(Plan_password,Hash_password)