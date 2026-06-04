from app.core.dependency import get_current_user
from fastapi import APIRouter,Depends
from app.models.user_model import User
from app.models.url_model import URLModel
from app.database.connection import get_db
from sqlalchemy.orm import Session
protected=APIRouter( 
    prefix="/protected",
    tags=["Protected"]
    )

@protected.get("/profile/")
def hero_section(current_user:str =Depends(get_current_user)):

    return {"user Detail":f"welcome {current_user} "}
@protected.get("/history/")
def history(current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):
    user=db.query(User).filter(User.username==current_user).first()
    if user:
        url_log=db.query(URLModel).filter(URLModel.user_id==user.id).order_by(URLModel.scan_time.desc()).all()
        return {
                "status": "success",
                "message": "URL history retrieved successfully.",
                "data": {
                    "status": "success",
                    "message": "History retrieved successfully",
                    "username": user.username,
                    "total_records": len(url_log),
                    "history": url_log
                }
            }

    else:
        return {
                "status": "error",
                "message": "User not found."
            }    
    
@protected.delete("/delete/{url_id}/")
def delete_url(url_id: int,current_user: str = Depends(get_current_user),db: Session = Depends(get_db)):
    user = db.query(User).filter(
        User.username == current_user
    ).first()

    if not user:
        return {
            "status": "error",
            "message": "User not found"
        }

    url = db.query(URLModel).filter(
        URLModel.user_id == user.id,
        URLModel.url_id == url_id
    ).first()

    if not url:
        return {
            "status": "error",
            "message": "URL record not found"
        }

    db.delete(url)
    db.commit()

    return {
        "status": "success",
        "message": f"URL record {url_id} deleted successfully"
    }
        
