import json
import requests
import os
from datetime import datetime

URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:12b"

def get_current_date():
    return datetime.now().strftime("%A %d %B %Y, %H:%M")

def list_files(folder = "."):
    try:
        return "\n".join(os.listdir(folder)) or "(empty)"
    except Exception as err:
        return f"Error: {err}"

TOOLS = {
    "get_current_datetime": get_current_date,
    "list_files": list_files
}

## descriptions the model will read when figuring what tools to use
TOOL_SCHEMAS = [
    {"type": "function", "function": {
        "name": "get_current_datetime",
        "description": "Get the current time on the users computer.",
        "parameters": {"type": "object", "properties": {}, "required": []},
    }},
    {"type": "function", "function":{
        "name": "list_files",
        "description": "Lists all the files and folders inside a users folder.",
        "parameters": {
            "type": "object",
            "properties": {
                "folder": {"type": "string", "description": "Folder path"}
            },
            "required": [],
        },
    }},
]


def ask_model(messages):
    """Send the conversations, stream any text and return (text, tool_calls)"""
    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": TOOL_SCHEMAS,
        "stream": True,
        "think": False, #note: set back to True when not testing
        "keep_alive": "30m",
    }
    text, tool_calls = "", []
    with requests.post(URL, json=payload, stream=True) as r:
        for line in r.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)
            if "error" in chunk:
                print(f"\n[ERROR] {chunk['error']}")
                break
            message = chunk.get("message", {})
            piece = message.get("content", "")
            print(piece, end="", flush=True)
            text += piece
            tool_calls += message.get("tool_calls", [])
    return text, tool_calls

def run_tool(call):
    name = call["function"]["name"]
    args = call["function"].get("arguments", {}) or {}
    func = TOOLS.get(name)
    if func is None:
        return f"Error: unknown tool '{name}'"
    try:
        return str(func(**args))
    except Exception as err:
        return f"Error running {name}: {err}"

messages = [{"role": "system", "content": "Use your tools when they help."}]

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in {"exit", "quit"}:
        break
    messages.append({"role": "user", "content": user_input})
    print("Agent: ", end="")

    while True:
        text, tool_calls = ask_model(messages)

        assistant_message = {"role": "assistent", "content": text}
        if tool_calls:
            assistant_message["tool_calls"] = tool_calls
        messages.append(assistant_message)

        if not tool_calls:
            break

        for call in tool_calls:
            result = run_tool(call)
            messages.append({"role": "tool", "tool_name": call["function"]["name"], "content": result})

