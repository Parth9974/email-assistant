from sqlalchemy.orm import Session

from app import models, schemas

def create_email(db: Session, email: schemas.EmailCreate):
    db_email = models.Email(
        user_id=email.user_id,
        gmail_message_id=email.gmail_message_id,
        sender=email.sender,
        recipient=email.recipient,
        subject=email.subject,
        body=email.body,
        received_at=email.received_at,
    )

    db.add(db_email)
    db.commit()
    db.refresh(db_email)

    return db_email


def get_email(db: Session, email_id: int):
    return (
        db.query(models.Email)
        .filter(models.Email.id == email_id)
        .first()
    )


def get_emails(db: Session):
    return db.query(models.Email).all()


def get_email_by_gmail_id(db: Session, gmail_message_id: str):
    return (
        db.query(models.Email)
        .filter(models.Email.gmail_message_id == gmail_message_id)
        .first()
    )


def update_email(db: Session, email_id: int, email: schemas.EmailCreate):
    db_email = get_email(db, email_id)

    if not db_email:
        return None

    db_email.user_id = email.user_id
    db_email.gmail_message_id = email.gmail_message_id
    db_email.sender = email.sender
    db_email.recipient = email.recipient
    db_email.subject = email.subject
    db_email.body = email.body
    db_email.received_at = email.received_at

    db.commit()
    db.refresh(db_email)

    return db_email


def delete_email(db: Session, email_id: int):
    db_email = get_email(db, email_id)

    if not db_email:
        return None

    db.delete(db_email)
    db.commit()

    return db_email