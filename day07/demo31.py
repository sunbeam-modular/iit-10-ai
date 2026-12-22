# Agent Chatbot (no tools)
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
import os

llm = init_chat_model(
        "groq:openai/gpt-oss-20b", 
        api_key = os.getenv("GROQ_API_KEY"),
        temperature = 0.0
    )

agent = create_agent(
            model=llm, 
            tools=[], 
            system_prompt="""
                You are helpful assistant.
                Answer the user question in short.
            """
        )

# list to keep conversation history
conversation = []
while True:
    question = input("\nAsk anything: ")
    if question == "exit":
        break
    conversation.append({"role": "human", "content": question})
    result = agent.invoke({
        "messages": conversation
    })
    answer = result["messages"][-1]
    print("Answer:", answer.content)
    # result["messages"] keeps all messages list (human + ai)
    conversation = result["messages"]
