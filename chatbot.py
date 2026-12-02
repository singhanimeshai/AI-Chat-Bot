import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2"

conversation = []

print("Welcome to Animesh's AI Chatbot!")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    conversation.append({
        "role": "user",
        "content": user_input
    })

    payload = {
        "model": MODEL,
        "messages": conversation,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        ai_response = response.json()["message"]["content"]

        conversation.append({
            "role": "assistant",
            "content": ai_response
        })

        print("\nAI:", ai_response, "\n")

    except requests.exceptions.RequestException as e:
        print("Error communicating with Ollama:", e)