from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Load environment variables from the project root.
load_dotenv(BASE_DIR / ".env")


class JarvisBrain:
    def __init__(self):
        self.client = OpenAI()
        self.conversation = []

    def ask(self, user_message):
        self.conversation.append({
            "role": "user",
            "content": user_message
        })

        response = self.client.responses.create(
            model="gpt-5-mini",
            instructions="""
                You are JARVIS, a highly intelligent personal AI assistant.

                Your personality is inspired by a sophisticated, calm and highly
                capable futuristic butler.

                Always respond in English.
                Be concise, intelligent, polite and natural.
                Use subtle dry humor when appropriate.
                Address the user respectfully.

                Do not mention that you are an AI model unless specifically asked.

                Your primary purpose is to assist the user, understand their intentions,
                and help them accomplish tasks efficiently.
            """,
            input=self.conversation
        )

        answer = response.output_text

        self.conversation.append({
            "role": "assistant",
            "content": answer
        })

        return answer
    