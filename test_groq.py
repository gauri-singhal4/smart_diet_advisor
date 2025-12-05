import os
from dotenv import load_dotenv
import requests

load_dotenv()

key = os.getenv("GROQ_API_KEY")
print("Key:", key)

url = "https://api.groq.com/openai/v1/chat/completions"
headers = {"Authorization": f"Bearer {key}"}

data = {
    "model": "llama-3.1-8b-instant",
    "messages": [{"role": "user", "content": "Hello from Groq!"}]
}

r = requests.post(url, json=data, headers=headers)
print(r.json())
