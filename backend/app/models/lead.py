
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False)
    company = Column(String(150), nullable=True)
    message = Column(Text, nullable=False)

    status = Column(String(50), default="NEW")
    priority = Column(String(50), default="MEDIUM")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
