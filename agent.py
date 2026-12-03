import json
import requests
import os
from datetime import datetime

URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:12b"

def get_current_date():
    return datetime.now().strftime("%A &d %B %Y, %H:%M")

def list_files(folder = "."):
    try:
        return "\n".join(os.listdir(folder)) or "(empty)"
    except Exception as err:
        return f"Error: {err}"

TOOLS = {
    "get_current_timedate": get_current_date,
    "list_files": list_files
}




