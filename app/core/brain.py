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
    def __init__(self, status_callback=None):
        self.client = OpenAI()
        self.computer = ComputerTool()
        self.conversation = []
        self.status_callback = status_callback

    def _set_status(self, status, message):
        if self.status_callback:
            self.status_callback(status, message)

    def ask(self, user_message):
        self.conversation.append({
            "role": "user",
            "content": user_message
        })

        self._set_status("thinking", "Thinking")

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

                if item.name == "open_application":
                    self._set_status(
                        "processing",
                        f"Opening {arguments.get('application', 'application')}"
                    )

                elif item.name == "open_website":
                    self._set_status(
                        "processing",
                        "Opening website"
                    )

                elif item.name == "open_folder":
                    self._set_status(
                        "processing",
                        f"Opening {arguments.get('folder', 'folder')}"
                    )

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

            self._set_status("processing", "Processing")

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
    