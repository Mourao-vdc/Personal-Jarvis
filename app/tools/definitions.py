COMPUTER_TOOLS = [
    {
        "type": "function",
        "name": "open_application",
        "description": "Open an approved application on the Windows computer.",
        "parameters": {
            "type": "object",
            "properties": {
                "application": {
                    "type": "string",
                    "description": "The application to open. Supported applications include Chrome, Notepad, and Calculator."
                }
            },
            "required": ["application"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "open_website",
        "description": "Open a website in the user's default browser.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The complete URL to open."
                }
            },
            "required": ["url"],
            "additionalProperties": False
        },
        "strict": True
    },
    {
        "type": "function",
        "name": "open_folder",
        "description": "Open an approved folder on the Windows computer.",
        "parameters": {
            "type": "object",
            "properties": {
                "folder": {
                    "type": "string",
                    "description": "The folder to open. Supported folders include Projects, Desktop, Documents, and Downloads."
                }
            },
            "required": ["folder"],
            "additionalProperties": False
        },
        "strict": True
    }
]