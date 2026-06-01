from pydantic import EmailStr,BaseModel
class userRegister(BaseModel):
    id:int
    username:str
    email:EmailStr
    password:str

class userLogin(BaseModel):
    username:str
    password:str
        