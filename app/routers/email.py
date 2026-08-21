from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.crud import email
from app.database import SessionLocal

router = APIRouter(
    prefix="/emails",
    tags=["Emails"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.EmailResponse)
def create_email(
    email_data: schemas.EmailCreate,
    db: Session = Depends(get_db)
):
    return email.create_email(db=db, email=email_data)


@router.get("/", response_model=list[schemas.EmailResponse])
def get_emails(
    db: Session = Depends(get_db)
):
    return email.get_emails(db)


@router.get("/{email_id}", response_model=schemas.EmailResponse)
def get_email(
    email_id: int,
    db: Session = Depends(get_db)
):
    db_email = email.get_email(db, email_id)

    if db_email is None:
        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )

    return db_email


@router.put("/{email_id}", response_model=schemas.EmailResponse)
def update_email(
    email_id: int,
    email_data: schemas.EmailCreate,
    db: Session = Depends(get_db)
):
    updated_email = email.update_email(db, email_id, email_data)

    if updated_email is None:
        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )

    return updated_email


@router.delete("/{email_id}")
def delete_email(
    email_id: int,
    db: Session = Depends(get_db)
):
    deleted_email = email.delete_email(db, email_id)

    if deleted_email is None:
        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )

    return {
        "message": "Email deleted successfully"
    }