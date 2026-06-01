from app.core.dependency import get_current_user
from fastapi import APIRouter,Depends

protected=APIRouter( 
    prefix="/protected",
    tags=["Protected"]
    )

@protected.get("/profile/")
def profile(current_user:str =Depends(get_current_user)):

    return {"user Detail":f"welcome {current_user} "}

