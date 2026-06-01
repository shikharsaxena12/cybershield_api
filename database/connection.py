from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config.settings import DATABASE_URL
# Ensure DATABASE_URL is present and of correct type for create_engine
if not DATABASE_URL:
	raise ValueError("DATABASE_URL is not set")

engine=create_engine(str(DATABASE_URL))

sessionlocal=sessionmaker(autoflush=False,autocommit=False,bind=engine)

def get_db():
	db=sessionlocal()
	try:
		yield db
	finally:
		db.close()
			