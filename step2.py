import json, urllib.error, urllib.request
from pathlib import Path

FILE = Path("memory.json")
MAX = 20  # how many recent messages it remembers
SYSTEM = {"role": "system", "content": "You are Aurora, a helpful assistant. Use the earlier messages in this chat to answer questions about what the user told you."}

history = json.loads(FILE.read_text()) if FILE.exists() else []
print(f"(Loaded {len(history)} remembered messages. Type 'forget' to clear them.)")

while True:
    question = input("You: ").strip()
    if question.lower() == "quit":
        break
    if question.lower() == "forget":
        history = []
        FILE.write_text("[]")
        print("Aurora: Memory cleared.")
        continue
    if not question:
        continue
    history.append({"role": "user", "content": question})
    history = history[-MAX:]
    body = {"model": "qwen3:8b", "stream": False, "think": False, "messages": [SYSTEM] + history}
    request = urllib.request.Request("http://localhost:11434/api/chat",
        json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=300) as reply:
            answer = json.load(reply)["message"]["content"]
        print("Aurora:", answer)
        history.append({"role": "assistant", "content": answer})
        FILE.write_text(json.dumps(history[-MAX:]))
    except urllib.error.HTTPError as error:
        history.pop()
        print("Ollama error:", error.read().decode())
    except OSError as error:
        history.pop()
        print("Can't reach Ollama. Is it running?", error)
