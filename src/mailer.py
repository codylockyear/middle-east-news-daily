import os
import smtplib
from email.mime.text import MIMEText
from typing import List, Dict

def send(headlines: List[Dict]):
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", 587))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")
    to_email = os.getenv("TO_EMAIL")

    if not all([smtp_host, smtp_user, smtp_pass, to_email]):
        print("Missing email settings")
        return

    body_lines = ["Daily Palestine Headlines", "---"]
    for h in headlines:
        body_lines += [
            f"Original: {h['title']}",
            f"English : {h['title_en']}",
            f"Link    : {h['link']}",
            ""
        ]
    body = "\n".join(body_lines)

    msg = MIMEText(body)
    msg["Subject"] = "Daily Palestine Headlines"
    msg["From"] = smtp_user
    msg["To"] = to_email

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as s:
            s.starttls()
            s.login(smtp_user, smtp_pass)
            s.send_message(msg)
        print("Email sent!")
    except Exception as e:
        print(f"Email error: {e}")