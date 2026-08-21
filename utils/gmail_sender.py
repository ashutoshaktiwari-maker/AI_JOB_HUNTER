from email.mime.text import MIMEText
import base64

from googleapiclient.discovery import build
from utils.gmail_auth import get_gmail_credentials


def send_email(to_email, subject, body):

    creds = get_gmail_credentials()

    service = build("gmail", "v1", credentials=creds)

    message = MIMEText(body)

    message["to"] = to_email
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    service.users().messages().send(
        userId="me",
        body={"raw": raw}
    ).execute()

    print("✅ Email Sent Successfully")