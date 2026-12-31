from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_tavily.tavily_search import TavilySearch
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()

web_search = TavilySearch(max_results=3)

researcher_agent = create_agent(
                        model="ollama:qwen2.5:3b",
                        tools=[web_search],
                        system_prompt="""
                            You are expert researcher.
                            You get the latest results from internet using web search tool.
                        """
                    )
writer_agent = create_agent(
                        model="ollama:qwen3.5:4b",
                        tools=[],
                        system_prompt="""
                            You are expert report writer.
                            Write the structured report based on available research data.
                        """
                    )

class ReportState(BaseModel):
    question: str
    research: str = ""
    answer: str = ""

def researcher(state: ReportState):
    result = researcher_agent.invoke({
        "messages": [
            {"role": "user", "content": state.question}
        ]
    })
    research = result["messages"][-1].content
    return {"research": research}

def writer(state:ReportState):
    prompt = f"""
    Question: {state.question}

    Research:
    {state.research}
    """
    result = writer_agent.invoke({
        "messages": [
            {"role": "user", "content": prompt}
        ]
    })
    answer = result["messages"][-1].content
    return {"answer": answer}

builder = StateGraph(ReportState)
builder.add_node(researcher)
builder.add_node(writer)
builder.add_edge(START, "researcher")
builder.add_edge("researcher", "writer")
builder.add_edge("writer", END)
graph = builder.compile()

question = input("Ask Question: ")
result = graph.invoke({"question": question})
print("="*60)
print(result["research"])
print("="*60)
print(result["answer"])