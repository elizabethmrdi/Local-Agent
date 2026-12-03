import json 
import requests

URL = "http://localhost:11434/api/chat"
MODEL = "gemma4:12b"

messages = [{"role": "system", "content": "You are a helpful assistant." }]

while True:
    user_input = input("\nYou:")
    if user_input.lower() in {"exit", "quit"}:
        break

    messages.append({"role": "user", "content": user_input})

    reply = ""
    print("Agent: ", end="") 

    # stream=True means the answer arrives word by word, not all at once
    with requests.post(URL, json={"model": MODEL, "messages": messages, "stream": True}, stream=True) as r:
        for line in r.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)

            if "error" in chunk:
                print(f"\n[ERROR] {chunk['error']}")
                break

            message = chunk.get("message", {})
            if message.get("thinking"):
                print(f"\033[90m{message['thinking']}\033[0m", end="", flush=True)

            piece = message.get("content", "")
            print(piece, end="", flush=True)
            reply += piece

    messages.append({"role": "assistant", "content": reply})

