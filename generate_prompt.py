import os
import groq
import yaml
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


def generate_reflection_question():
    config = load_config()
    book_title = config["book"]["title"]
    book_desc = config["book"]["description"]

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY not found — set it in your .env file.")

    client = groq.Client(api_key=api_key)

    prompt = f"""
    You are a reflection-question generator.

    The user is currently reading this book:
    Title: {book_title}
    Description: {book_desc}

    Generate ONE powerful reflection question that pushes the reader
    to connect the book’s ideas to their own life decisions,
    habits, beliefs, emotions, or long-term goals.

    The question must be:
    - short
    - deep
    - actionable
    - philosophical or practical
    """

    # Use current Groq model (llama-3.1-70b-versatile is the replacement for llama3-70b-8192)
    model = config.get("llm", {}).get("model", "llama-3.1-70b-versatile")
    
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=64,
        temperature=0.7
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    question = generate_reflection_question()
    print(question)
