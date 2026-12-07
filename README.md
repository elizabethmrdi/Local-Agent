# Local-Agent

Building a personal AI aagent that runs entirely on my own laptop. I will be using an open weight
model, Googles `Gemma 4`, served locally by Ollama.

Around it i'm building agent tools and memory, as well as two interfaces, a terminal UI and desktop app.

## How it works

```
 ┌──────────────┐   ┌──────────────┐
 │ Terminal UI  │   │ Desktop app  │      ← interfaces (planned)
 └──────┬───────┘   └──────┬───────┘
        └───────┬──────────┘
         ┌──────▼───────┐
         │ Agent core   │  tools,  memory
         └──────┬───────┘
         ┌──────▼───────┐
         │ Local model  │  Gemma 4 via Ollama
         └──────────────┘
```

The model turns text into text. The agent is everything around it, it decides when to use a tool, how to run it safely,
feeding the result back and remembering things.

## So far
1. I can chat to the model
2. It can remember the conversation
3. The model can decide to call Python functions and use the results. This is executed in `agent.py`
   
The aim of the project is to get comfortable training AI and learn how they work.
