
import requests
import json

def ask_llm(question, product_data):

    prompt = f"""
You are a product information assistant.

Here is the product database:

{json.dumps(product_data, indent=2)}

Answer the user's question using only this information.

Rules:
- Never invent product information.
- Calculate price ranges accurately.
- Calculate averages accurately.
- If a product is ambiguous, ask for clarification.
- If information is unavailable, say so.
- Keep responses concise.

User question: {question}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.1",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]

