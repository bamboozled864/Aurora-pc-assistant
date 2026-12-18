import json, urllib.error, urllib.request

while True:
    question = input("You: ").strip()
    if question.lower() == "quit":
        break
    if not question:
        continue
    body = {"model": "qwen3:8b", "stream": False, "think": False,
            "messages": [{"role": "user", "content": question}]}
    request = urllib.request.Request("http://localhost:11434/api/chat",
        json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=300) as reply:
            print("Aurora:", json.load(reply)["message"]["content"])
    except urllib.error.HTTPError as error:
        print("Ollama error:", error.read().decode())
    except OSError as error:
        print("Can't reach Ollama. Is it running?", error)
