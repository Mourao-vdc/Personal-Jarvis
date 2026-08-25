import json
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from tools.computer import ComputerTool
from tools.definitions import COMPUTER_TOOLS


BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Load environment variables from the project root.
load_dotenv(BASE_DIR / ".env")


class JarvisBrain:
    def __init__(self):
        self.client = OpenAI()
        self.computer = ComputerTool()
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

                You have access to computer tools.
                Use them when the user explicitly asks you to perform an action
                on the computer.
            """,
            input=self.conversation,
            tools=COMPUTER_TOOLS
        )

        while True:
            tool_outputs = []

            for item in response.output:
                if item.type != "function_call":
                    continue

                arguments = json.loads(item.arguments)

                result = self.computer.execute(
                    item.name,
                    arguments
                )

                tool_outputs.append({
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": str(result)
                })

            if not tool_outputs:
                break

            self.conversation.extend(response.output)
            self.conversation.extend(tool_outputs)

            response = self.client.responses.create(
                model="gpt-5-mini",
                instructions="""
                    You are JARVIS, a highly intelligent personal AI assistant.

                    Always respond in English.
                    Be concise, intelligent, polite and natural.
                    Address the user respectfully.

                    Report the result of computer actions clearly.
                """,
                input=self.conversation,
                tools=COMPUTER_TOOLS
            )

        answer = response.output_text

        self.conversation.append({
            "role": "assistant",
            "content": answer
        })

        return answer
    