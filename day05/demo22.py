from langchain.chat_models import init_chat_model
import os

LLM = "groq:openai/gpt-oss-20b"
LLM_API_KEY = os.getenv("GROQ_API_KEY")
# LLM = "google_genai:gemini-2.5-flash"
# LLM_API_KEY = os.getenv("GEMINI_API_KEY")
# LLM = "ollama:deepseek-r1:1.5b"
# LLM_API_KEY = "dummy-key"

llm = init_chat_model(model=LLM, api_key=LLM_API_KEY)
while True:
    question = input("Ask Anything: ")
    if question == "exit":
        break
    respobj = llm.invoke(question)
    print("Answer:", respobj.content)
