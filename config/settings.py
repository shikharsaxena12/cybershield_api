from dotenv import load_dotenv
import os
load_dotenv()

DATABASE_URL=os.getenv("DATABASE_URL")
if DATABASE_URL is None:
    raise ValueError("DATABASE_URL is missing in .env")
SECRET_KEY = os.getenv("SECRET_KEY")
if SECRET_KEY is None:
    raise ValueError("SECRET_KEY is missing in .env")
ALGORITHM = "HS256"
TOKEN_EXPIRE_TIME=30
supported_protocols = os.getenv("supported_protocols")
secure_protocols =os.getenv("secure_protocols")
