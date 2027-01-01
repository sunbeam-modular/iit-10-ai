from langchain.agents import create_agent
from langchain.tools import tool

@tool
def add(a:int, b:int)->int:
    "this tool perform addition of two numbers and retun the result"
    return a + b

agent = create_agent(
            "groq:openai/gpt-oss-20b",
            tools=[add]
        )
agent.get_graph().draw_mermaid_png(output_file_path="agent.png")

