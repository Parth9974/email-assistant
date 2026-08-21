from fastapi import APIRouter

from app.services.gmail import get_gmail_service
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import SessionLocal
from app.services.gmail import sync_emails

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/gmail")
def gmail_auth():
    service = get_gmail_service()

    profile = service.users().getProfile(userId="me").execute()

    return {
        "message": "Authentication successful!",
        "email": profile["emailAddress"],
        "total_messages": profile["messagesTotal"]
    }

@router.post("/gmail/sync")
def sync_gmail(
    db: Session = Depends(get_db)
):
    return sync_emails(db)