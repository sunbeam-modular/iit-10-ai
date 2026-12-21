import os
from langchain.chat_models import init_chat_model

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

while True:
    question = input("\nAsk anything: ")
    if question == "exit":
        break
    result = llm.stream(question)
    for chunk in result:
        print(chunk.content, end="")

# llm.invoke() -- get complete answer from LLM and return it
# llm.stream() -- get answer in chunks from LLM and return as iterator.
#   most useful in chatbot like UI.
