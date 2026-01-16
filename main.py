from generate_prompt import generate_reflection_question
from email_sender import send_email
from pathlib import Path
import yaml

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.absolute()

def main():
    question = generate_reflection_question()
    config = load_config()
    book_title = config["book"]["title"]
    
    subject = "Your Daily Reflection Question"
    
    # Plain text version
    body = f"Here is your reflection prompt for today:\n\n{question}"
    
    # HTML formatted version
    html_body = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
                line-height: 1.6;
                color: #1a1a1a;
                max-width: 600px;
                margin: 0 auto;
                padding: 20px;
                background-color: #ffffff;
            }}
            .container {{
                background-color: #ffffff;
                border-left: 4px solid #ff8c00;
                padding: 30px;
                margin: 20px 0;
            }}
            .header {{
                color: #0021A5;
                font-size: 24px;
                font-weight: 600;
                margin-bottom: 10px;
            }}
            .book-info {{
                color: #666666;
                font-size: 14px;
                margin-bottom: 25px;
                font-style: italic;
            }}
            .question {{
                background-color: #FA4616;
                border-left: 3px solid #FA4616;
                padding: 20px;
                margin: 20px 0;
                font-size: 18px;
                line-height: 1.8;
                color: #1a1a1a;
            }}
            .footer {{
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid #e0e0e0;
                color: #666666;
                font-size: 12px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">📖 Daily Reading Reflection Question</div>
            <div class="book-info">Reading: {book_title}</div>
            <div class="question">{question}</div>
            <div class="footer">
                <p>Take a moment to reflect on this question today.</p>
            </div>
        </div>
    </body>
    </html>
    """

    send_email(subject, body, html_body)
    print("Daily reflection email sent!")


def load_config():
    config_path = SCRIPT_DIR / "config.yaml"
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


if __name__ == "__main__":
    main()
