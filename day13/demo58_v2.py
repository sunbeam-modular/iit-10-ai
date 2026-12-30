import operator
from typing import Annotated
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

# user <-> assistant loop 10 times
#   1. return label from routing function
#   2. maintain all messages in a list

class ChatState(BaseModel):
    messages: Annotated[list[str], operator.add] = []
    count: int = 0

def user(state: ChatState):
    print("user() called")
    return {"messages": ["Hi!"], "count": state.count+1}

def assistant(state: ChatState):
    print("assistant() called")
    return {"messages": ["Bye!"], "count": state.count+1}

def check_count(state: ChatState):
    if state.count < 10:
        return "continue"   # return the destination label
    else:
        return "stop"       # return the destination label

builder = StateGraph(ChatState)
builder.add_node(user)
builder.add_node(assistant)
builder.add_edge(START, "user")
builder.add_edge("user", "assistant")
builder.add_conditional_edges("assistant", check_count, {
    "continue": "user",
    "stop": END
})
graph = builder.compile()
# graph.get_graph().draw_mermaid_png(output_file_path="demo58_v2.png")
result = graph.invoke(ChatState())
print("Result:", result)
