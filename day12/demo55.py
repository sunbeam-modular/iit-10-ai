# langgraph first demo
# input customer name, and greet the customer.

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# langgraph state can be maintained using TypedDict or Pydantic
class CustomerState(TypedDict):
    id: int
    name: str = ""
    greeting: str = ""

# langgraph nodes - node1: get_customer(), node2: greet_customer()
#   node arg is langgraph state
def get_customer(state: CustomerState):
    print(f"get_customer() called:", state['id'])
    if state['id'] == 101:
        return { "name": "Nilesh" }
    if state['id'] == 102:
        return { "name": "Vishal" }
    if state['id'] == 103:
        return { "name": "Manisha" }
    return { "name": "Unknown" }

def greet_customer(state: CustomerState):
    print(f"greet_customer() called:", state['id'])
    message = f"Hello, {state['name']}"
    return { "greeting": message }

# define langgraph builder
builder = StateGraph(CustomerState)
# register nodes in langgraph
builder.add_node(get_customer)
builder.add_node(greet_customer)
# setup edges in langgraph
builder.add_edge(START, "get_customer")
builder.add_edge("get_customer", "greet_customer")
builder.add_edge("greet_customer", END)
# create the graph
graph = builder.compile()
# show the graph
# graph.get_graph().draw_mermaid_png(output_file_path="graph.png")
# invoke the graph - START to END
cust_id = int(input("Enter customer id: "))
result = graph.invoke({"id": cust_id})
print("Result:\n", result)
