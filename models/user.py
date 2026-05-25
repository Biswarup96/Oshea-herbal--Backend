# models/user.py

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "oshea_credential"

    id = Column(Integer, primary_key=True, index=True)
    role = Column(String(20))
    email = Column(String(255), unique=True)
    mobile_no = Column(String(15), unique=True)
    password_hash = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
