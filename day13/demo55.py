# enhanced demo55 from day12
#   1. using pydantic instead of TypedDict
#   2. START -> get_customer -> get_category -> greet_customer -> END
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel

class CustomerState(BaseModel):
    id: int
    name: str = None
    category: str = None
    greet: str = None

def get_customer(state: CustomerState):
    if state.id == 50:
        return { "name": "Nilesh" }
    if state.id == 150:
        return { "name": "Vishal" }
    if state.id == 1:
        return { "name": "Manisha" }
    return { "name": "Unknown" }

def get_category(state: CustomerState):
    if state.id < 100:
        return {"category": "premium"}
    return {"category": "regular"}

def greet_customer(state: CustomerState):
    return {"greet": f"Hello, {state.category} customer - {state.name}"}

builder = StateGraph(CustomerState)
builder.add_node(get_customer)
builder.add_node(get_category)
builder.add_node(greet_customer)

builder.add_edge(START, "get_customer")
builder.add_edge("get_customer", "get_category")
builder.add_edge("get_category", "greet_customer")
builder.add_edge("greet_customer", END)
graph = builder.compile()

# graph.get_graph().draw_mermaid_png(output_file_path="lang-graph01.png")

cust_id = int(input("enter customer id: "))
result = graph.invoke(CustomerState(id=cust_id))
print("RESULT:", result)
