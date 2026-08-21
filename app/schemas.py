from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Optional


# ---------- User Schemas ----------

class UserCreate(BaseModel):
    google_id: str
    name: str
    email: EmailStr


class UserResponse(BaseModel):
    id: int
    google_id: str
    name: str
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ---------- Email Schemas ----------

class EmailCreate(BaseModel):
    user_id: int
    gmail_message_id: str
    sender: EmailStr
    recipient: EmailStr
    subject: str
    body: str
    received_at: datetime


class EmailResponse(BaseModel):
    id: int
    user_id: int
    gmail_message_id: str
    sender: EmailStr
    recipient: EmailStr
    subject: str
    body: str
    received_at: datetime
    processed: bool

    model_config = ConfigDict(from_attributes=True)

# ---------- Task Schemas ----------
class TaskCreate(BaseModel):
    email_id: int
    title: str
    description: Optional[str] = None
    deadline: Optional[datetime] = None
    priority: str = "Medium"
    status: str = "Pending"
    confidence: Optional[float] = None

class TaskResponse(BaseModel):
    id: int
    email_id: int
    title: str
    description: Optional[str]
    deadline: Optional[datetime]
    priority: str
    status: str
    confidence: Optional[float]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)