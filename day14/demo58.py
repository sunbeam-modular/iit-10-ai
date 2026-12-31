# revision of yesterday's demo58_v2.py

from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel
from typing import Annotated
import operator

class ChatState(BaseModel):
    messages: Annotated[list[str], operator.add]  = []
    count: int = 0

def user(state: ChatState):
    return { "messages": ["Hi!"], "count": state.count + 1}

def assistant(state: ChatState):
    return { "messages": ["Bye!"], "count": state.count + 1}

def check_count(state: ChatState):
    if state.count >= 10:
        return "stop"
    return "continue"

builder = StateGraph(ChatState)
builder.add_node(user)
builder.add_node(assistant)
builder.add_edge(START, "user")
builder.add_edge("user", "assistant")
builder.add_conditional_edges("assistant", check_count, {
    "stop": END,
    "continue": "user"
})
graph = builder.compile()

result = graph.invoke({})
print(result)

