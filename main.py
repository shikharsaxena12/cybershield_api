from fastapi import FastAPI
from app.database.base import Base
from app.database.connection import engine
from app.routes.auth_routes import router
from app.routes.protected_routes import protected
from app.routes.urlscanner_routers import urlScanners
app = FastAPI()

app.include_router(router)
app.include_router(protected)
app.include_router(urlScanners)
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "CyberShield Running"}
