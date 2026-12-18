from langchain_ollama import ChatOllama
import os

LLM = "qwen3.5:4b"
llm = ChatOllama(model=LLM)

question = input("Ask Anything: ")
respobj = llm.invoke(question)
print("Answer:", respobj.content)
