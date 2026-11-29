"""Optional SMTP email alert notifications for negative reviews."""

import os
import smtplib
from email.mime.text import MIMEText


def send_negative_review_alert(
    product_name: str,
    review_text: str,
    summary: str,
    sentiment: str,
    tone: str,
    smtp_server: str = "smtp.gmail.com",
    smtp_port: int = 587,
) -> bool:
    """Send an email alert if SMTP credentials are configured and sentiment is negative."""
    if sentiment.strip().lower() != "negative":
        return False

    sender = os.environ.get("ALERT_SENDER_EMAIL")
    password = os.environ.get("ALERT_SENDER_PASSWORD")
    receiver = os.environ.get("ALERT_RECEIVER_EMAIL")
    if not (sender and password and receiver):
        return False

    body = (
        f"Negative Review Alert for {product_name}\n\n"
        f"Tone: {tone}\nSummary: {summary}\n\nFull Review:\n{review_text}"
    )
    msg = MIMEText(body)
    msg["Subject"] = f"[Alert] Negative Customer Review: {product_name}"
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP(smtp_server, smtp_port, timeout=15) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
    return True
