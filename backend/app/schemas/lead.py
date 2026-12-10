
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class LeadCreate(BaseModel):
    name: str
    email: EmailStr
    company: Optional[str] = None
    message: str


class LeadResponse(BaseModel):
    id: int
    name: str
    email: str
    company: Optional[str]
    message: str
    status: str
    priority: str
    created_at: datetime
    intent: Optional[str] = None
    category: Optional[str] = None
    summary: Optional[str] = None
    recommended_action: Optional[str] = None

    model_config = {"from_attributes": True}


class LeadUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    company: Optional[str] = None
    message: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
