from fastapi import APIRouter,Depends
from app.services.scanners.report_service import url_scans
from app.core.dependency import get_current_user
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.schemas.url_schema import url
from app.models.user_model import User
from app.models.url_model import URLModel
from app.services.ssl_service_report import ssl_cerification_report
from app.services.geo_location_report import get_ip_info
urlScanners=APIRouter( 
    prefix="/url_scanners",
    tags=["url_scanners"]
    )
@urlScanners.post("/scan")
def scan_url(url_to_send:url,current_user:str=Depends(get_current_user),db:Session=Depends(get_db)):
    CURRENT_USER=db.query(User).filter(User.username==current_user).first()
    if CURRENT_USER:
        url_string=str(url_to_send.url_str).strip()
        url_scan_report=url_scans(url_string)
        ssl_report=ssl_cerification_report(url_string)
        geo_location_report=get_ip_info(url_string)
        new_report=URLModel(url=url_string,status=url_scan_report["status"],scan_report=url_scan_report,geo_location_report=geo_location_report,ssl_report=ssl_report,user_id=CURRENT_USER.id)
        db.add(new_report)
        db.commit()
        db.refresh(new_report)
        return new_report
    else:
        return {
                "status": "error",
                "message": "User not found."
            }    
