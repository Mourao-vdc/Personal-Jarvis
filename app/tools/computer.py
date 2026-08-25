import os
import subprocess
import webbrowser
from pathlib import Path


class ComputerTool:
    # Only explicitly approved applications can be launched by JARVIS.
    ALLOWED_APPLICATIONS = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
    }

    # Only explicitly approved applications can be launched by JARVIS.
    ALLOWED_FOLDERS = {
        "projects": Path.home() / "Projects",
        "desktop": Path.home() / "Desktop",
        "documents": Path.home() / "Documents",
        "downloads": Path.home() / "Downloads",
    }

    def open_application(self, application):
        application = application.lower()

        if application not in self.ALLOWED_APPLICATIONS:
            return False, f"Application '{application}' is not allowed."

        path = self.ALLOWED_APPLICATIONS[application]

        try:
            subprocess.Popen(path)
            return True, f"Opening {application}."

        except FileNotFoundError:
            return False, f"Could not find {application}."

    def open_website(self, url):
        try:
            webbrowser.open(url)
            return True, f"Opening {url}."

        except Exception as error:
            return False, str(error)

    def open_folder(self, folder):
        folder = folder.lower()

        if folder not in self.ALLOWED_FOLDERS:
            return False, f"Folder '{folder}' is not allowed."

        path = self.ALLOWED_FOLDERS[folder]

        if not path.exists():
            return False, f"Folder does not exist: {path}"

        try:
            os.startfile(path)
            return True, f"Opening {folder}."

        except Exception as error:
            return False, str(error)

    def execute(self, tool_name, arguments):
        if tool_name == "open_application":
            return self.open_application(
                arguments.get("application", "")
            )

        if tool_name == "open_website":
            return self.open_website(
                arguments.get("url", "")
            )

        if tool_name == "open_folder":
            return self.open_folder(
                arguments.get("folder", "")
            )

        return False, f"Unknown computer tool: {tool_name}"
    