# defines what tables should exist
from app.database import Base
from sqlalchemy import Column, Enum, Integer, String, DateTime
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from datetime import datetime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import Float, Text
    
class Email(Base):
    __tablename__ = "emails"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    gmail_message_id: Mapped[str] = mapped_column(unique=True)
    sender: Mapped[str]
    recipient: Mapped[str]
    subject: Mapped[str]
    body: Mapped[str]
    received_at: Mapped[datetime]
    processed: Mapped[bool] = mapped_column(default=False)

    # Each email belongs to one user
    user: Mapped["User"] = relationship(back_populates="emails")
    tasks = relationship(
    "Task",
    back_populates="email",
    cascade="all, delete"
)

class User(Base):
    __tablename__="users"
    id:Mapped[int]=mapped_column(Integer, primary_key=True)
    google_id:Mapped[str]=mapped_column(String, unique=True, index=True)
    name:Mapped[str]=mapped_column(String)
    email:Mapped[str]=mapped_column(String,unique=True)
    created_at:Mapped[datetime]=mapped_column(DateTime, default=datetime.now)

    emails: Mapped[list["Email"]] = relationship(back_populates="user")

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    email_id = Column(Integer, ForeignKey("emails.id"), nullable=False)

    title = Column(String, nullable=False)
    description = Column(Text)

    deadline = Column(DateTime)

    class Priority(str, Enum):
        LOW = "Low"
        MEDIUM = "Medium"
        HIGH = "High"


    class Status(str, Enum):
        PENDING = "Pending"
        COMPLETED = "Completed"

    confidence = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    email = relationship(
        "Email",
        back_populates="tasks"
    )