import requests
import json
import os

LLM_URL = "http://127.0.0.1:11434/v1/chat/completions"
LLM_API_KEY = "dummy-key"
LLM = "deepseek-r1:1.5b"

while True:
    question = input("Ask any question: ")
    if question == "exit":
        break
    req_body = {
        "model": LLM,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }
    req_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LLM_API_KEY}"
    }
    try:
        response = requests.post(LLM_URL, data=json.dumps(req_body), headers=req_headers)
        response.raise_for_status()
        result = response.json()
        answer = result["choices"][0]["message"]["content"]
        print("Answer:", answer)
    except Exception as err:
        print("ERROR:", err)
