from pathlib import Path
from app.services.gemini import extract_tasks
from app.crud import task as task_crud
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import base64
from email.utils import parsedate_to_datetime
from bs4 import BeautifulSoup

from app.crud import email as email_crud
from app import schemas

# Gmail read-only permission
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

BASE_DIR = Path(__file__).resolve().parents[2]
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"


def get_gmail_service():
    creds = None

    # Load existing token if it exists
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # If there are no valid credentials, authenticate
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE,
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token for future use
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)

    return service


def list_messages(service, max_results=10):
    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    return results.get("messages", [])


def get_message(service, message_id):
    return service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()


def get_header(headers, name):
    for header in headers:
        if header["name"] == name:
            return header["value"]
    return ""


def extract_body(payload):
    """
    Extract email body from Gmail payload.
    Prefers plain text, falls back to HTML converted to text.
    """

    def decode(data):
        return base64.urlsafe_b64decode(data).decode(
            "utf-8",
            errors="ignore"
        )

    def walk_parts(parts):
        plain_text = None
        html_text = None

        for part in parts:
            mime = part.get("mimeType", "")

            if mime == "text/plain":
                data = part.get("body", {}).get("data")
                if data:
                    plain_text = decode(data)

            elif mime == "text/html":
                data = part.get("body", {}).get("data")
                if data:
                    html = decode(data)
                    html_text = BeautifulSoup(
                        html,
                        "html.parser"
                    ).get_text(separator="\n")

            elif "parts" in part:
                nested_plain, nested_html = walk_parts(part["parts"])
                plain_text = plain_text or nested_plain
                html_text = html_text or nested_html

        return plain_text, html_text

    data = payload.get("body", {}).get("data")

    if data:
        return decode(data)

    if "parts" in payload:
        plain, html = walk_parts(payload["parts"])
        return plain or html or ""

    return ""


def sync_emails(db, max_results=10):
    service = get_gmail_service()

    messages = list_messages(service, max_results)

    synced = 0

    for msg in messages:

        gmail_message = get_message(service, msg["id"])

        headers = gmail_message["payload"]["headers"]

        gmail_id = gmail_message["id"]

        # Skip duplicates
        if email_crud.get_email_by_gmail_id(db, gmail_id):
            continue

        sender = get_header(headers, "From")
        recipient = get_header(headers, "To")
        subject = get_header(headers, "Subject")
        date = get_header(headers, "Date")

        body = extract_body(gmail_message["payload"])

        email = schemas.EmailCreate(
            user_id=1,
            gmail_message_id=gmail_id,
            sender=sender,
            recipient=recipient,
            subject=subject,
            body=body,
            received_at=parsedate_to_datetime(date)
        )

        saved_email = email_crud.create_email(db, email)
        extracted = extract_tasks(
            subject=subject,
            body=body
        )
        for task in extracted.tasks:

            task_data = schemas.TaskCreate(
                email_id=saved_email.id,
                title=task.title,
                description=task.description,
                deadline=task.deadline,
                priority=task.priority,
                confidence=task.confidence,
            )

            task_crud.create_task(db, task_data)
        synced += 1

    return {
        "message": f"{synced} emails synced successfully."
    }