# ChatBot maintaining Chat History

import os
from langchain.chat_models import init_chat_model

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

messages = [{
    "role": "system",
    "content": "You are helpful assistant. Talk to the point."
}]

while True:
    question = input("\nAsk anything: ")
    if question == "exit":
        break
    messages.append({
        "role": "user",
        "content": question
    })
    answer = llm.invoke(messages)
    print("Answer:", answer.content)
    messages.append({
            "role": "assistant",
            "content": answer.content
        })
