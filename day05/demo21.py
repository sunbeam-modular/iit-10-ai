from langchain_groq import ChatGroq
import os

LLM = "openai/gpt-oss-20b"
LLM_API_KEY = os.getenv("GROQ_API_KEY")
llm = ChatGroq(model=LLM, api_key=LLM_API_KEY)

question = input("Ask Anything: ")
respobj = llm.invoke(question)
print("Answer:", respobj.content)
