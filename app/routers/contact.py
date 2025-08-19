from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings

router = APIRouter(
    prefix="/contact",
    tags=["contact"]
)

class ContactForm(BaseModel):
    name: str
    email: str
    message: str

@router.post("/")
async def send_contact_email(contact: ContactForm):
    # Agar SMTP sozlamalari yo'q bo'lsa, xato qaytaramiz
    if not settings.EMAIL_USER or not settings.EMAIL_PASS:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Email sending service is not configured."
        )

    sender_email = settings.EMAIL_USER
    receiver_email = settings.EMAIL_USER
    password = settings.EMAIL_PASS

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"Yangi Xabar: {contact.name}"
    msg["From"] = sender_email
    msg["To"] = receiver_email
    
    text = f"Yuboruvchi: {contact.name}\nEmail: {contact.email}\nXabar: {contact.message}"
    part1 = MIMEText(text, "plain")
    msg.attach(part1)

    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        return {"message": "Email successfully sent!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Email yuborishda xato: {e}")