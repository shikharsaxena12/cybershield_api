from jose import jwt,JWTError,ExpiredSignatureError
from datetime import datetime,timedelta
from app.config.settings import TOKEN_EXPIRE_TIME,SECRET_KEY,ALGORITHM

def Create_token(data:dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=TOKEN_EXPIRE_TIME)
    to_encode.update({"exp":expire})
    token=jwt.encode(to_encode,str(SECRET_KEY),algorithm=ALGORITHM)
    return token
def verify_token(token:str):
    try:
        payload = jwt.decode(token, str(SECRET_KEY), algorithms=[ALGORITHM])
        return payload.get("sub")
    except ExpiredSignatureError:
        raise Exception("Token has expired")
    except JWTError:
        raise Exception("Invalid token")
    except:
         return None
