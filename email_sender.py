import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import yaml
import os
from pathlib import Path
from dotenv import load_dotenv

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.absolute()

# Load .env file from script directory
load_dotenv(dotenv_path=SCRIPT_DIR / ".env")


def load_config():
    config_path = SCRIPT_DIR / "config.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def send_email(subject, body, html_body=None):
    """
    Send an email with optional HTML formatting.
    
    Args:
        subject: Email subject line
        body: Plain text body (fallback for email clients that don't support HTML)
        html_body: Optional HTML formatted body (if None, body will be used as plain text)
    """
    config = load_config()
    email_conf = config["email"]

    sender = email_conf["sender"]
    password = os.getenv("EMAIL_PASSWORD")  # read from env
    recipient = email_conf["recipient"]
    smtp_server = email_conf["smtp_server"]
    smtp_port = email_conf["smtp_port"]

    if not password:
        raise RuntimeError("EMAIL_PASSWORD not found — set it in your .env file.")

    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = recipient
    
    # Add plain text version
    message.attach(MIMEText(body, "plain"))
    
    # Add HTML version if provided
    if html_body:
        message.attach(MIMEText(html_body, "html"))

    context = ssl.create_default_context()

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls(context=context)
        server.login(sender, password)
        server.sendmail(sender, recipient, message.as_string())


if __name__ == "__main__":
    # Test email functionality
    test_subject = "Test Email - Daily Book Reflection Sender"
    test_body = """This is a test email to verify the email functionality is working correctly.

If you received this email, the email sender is configured properly!

You can now use the main.py script to send daily reflection questions.
"""
    
    test_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                color: #1a1a1a;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
                background-color: #ffffff;
            }
            .container {
                background-color: #ffffff;
                border-left: 4px solid #ff8c00;
                padding: 30px;
                margin: 20px 0;
            }
            .header {
                color: #ff8c00;
                font-size: 24px;
                font-weight: 600;
                margin-bottom: 20px;
            }
            .content {
                color: #1a1a1a;
                font-size: 16px;
                line-height: 1.8;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">✓ Test Email</div>
            <div class="content">
                <p>This is a test email to verify the email functionality is working correctly.</p>
                <p>If you received this email, the email sender is configured properly!</p>
                <p>You can now use the main.py script to send daily reflection questions.</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    try:
        send_email(test_subject, test_body, test_html)
        print("✓ Test email sent successfully!")
        print(f"  Check your inbox at: {load_config()['email']['recipient']}")
    except Exception as e:
        print(f"✗ Error sending test email: {e}")