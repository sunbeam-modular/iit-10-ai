# generate -> evaluate -> update status -> improve
#   with content by LLM and dummy evaluation
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel
from langchain.chat_models import init_chat_model

writer_llm = init_chat_model(model="ollama:llama3.2")

class ResponseState(BaseModel):
    question: str       # given by user -- graph.invoke()
    content: str = ""   # by generate_content() | improve_content()
    score: int = 0      # by evaluate_content()
    feedback: str = ""  # by evaluate_content()
    status: str = ""    # by update_status() -- approved | improve

def generate_content(state: ResponseState):
    print("generate_content() called")
    prompt = f"Topic: {state.question}\nWord limit: 1000 words."
    ai_msg = writer_llm.invoke(prompt)
    return {"content": ai_msg.content}

def improve_content(state: ResponseState):
    print("improve_content() called")
    prompt = f"""
        Topic: {state.question}
        Word limit: 1000 words.
        
        Previous Answer: {state.content}
 
        Feedback: {state.feedback}
    """
    ai_msg = writer_llm.invoke(prompt)
    return {"content": ai_msg.content}

def evaluate_content(state: ResponseState):
    print("evaluate_content() called")
    score = state.score + 30    # dummy evaluation
    feedback = "You can write this even better."
    return {"score": score, "feedback": feedback}

def update_status(state: ResponseState):
    print("update_status() called")
    if state.score >= 85:
        return {"status": "approved"}
    return {"status": "improve"}

def check_status(state: ResponseState):
    print("routing fn: check_status() called")
    if state.status == "approved":
        return "stop"
    return "rewrite"

builder = StateGraph(ResponseState)
builder.add_node(generate_content)
builder.add_node(improve_content)
builder.add_node(evaluate_content)
builder.add_node(update_status)
builder.add_edge(START, "generate_content")
builder.add_edge("generate_content", "evaluate_content")
builder.add_edge("evaluate_content", "update_status")
builder.add_edge("improve_content", "evaluate_content")
builder.add_conditional_edges("update_status", check_status, {
    "stop": END,
    "rewrite": "improve_content"
})
graph = builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

question = input("Enter Question: ")
result = graph.invoke({"question": question})
print("Final Answer:\n")
print(result["content"], "\n\n")
print("Final Score:", result["score"])
