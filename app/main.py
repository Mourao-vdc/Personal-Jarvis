from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

client = OpenAI()

response = client.responses.create(
    model="gpt-5-mini",
    input="Hello, JARVIS. Introduce yourself in one sentence."
)

print(response.output_text)