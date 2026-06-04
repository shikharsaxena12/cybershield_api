from __future__ import annotations
from sqlalchemy import Integer, String, ForeignKey, DateTime, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base
class URLModel(Base):
    __tablename__ = "url_scans"
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"))
    url_id:Mapped[int]=mapped_column(Integer,primary_key=True,autoincrement=True)
    url:Mapped[str]=mapped_column(String(500),nullable=False)
    scan_time:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now())
    status:Mapped[str]=mapped_column(String(30),nullable=False)
    scan_report:Mapped[dict]=mapped_column(JSON,nullable=False)
    geo_location_report:Mapped[dict]=mapped_column(JSON,nullable=False)
    ssl_report:Mapped[dict]=mapped_column(JSON,nullable=False)
    user:Mapped["User"]=relationship(back_populates="urls")
