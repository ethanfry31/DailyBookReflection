import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
TO_EMAIL = EMAIL_USER  # send to yourself for testing
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

subject = "Test: Daily Reflection"
body = "This is a test email from your reflection project."

# Create email message
message = MIMEMultipart()
message["From"] = EMAIL_USER
message["To"] = TO_EMAIL
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

# Send email
context = ssl.create_default_context()
with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
    server.starttls(context=context)
    server.login(EMAIL_USER, EMAIL_PASSWORD)
    server.sendmail(EMAIL_USER, TO_EMAIL, message.as_string())

print("Test email sent!")
