# generate -> evaluate -> update status -> improve
#   with content by LLM1 and evaluation by LLM2

from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel
from langchain.chat_models import init_chat_model

class EvaluatorOutput(BaseModel):
    marks: int
    feedback: str

writer_llm = init_chat_model(model="ollama:llama3.2")
evaluator_llm = init_chat_model(model="groq:qwen/qwen3.8-27b")\
                    .with_structured_output(EvaluatorOutput)

class ResponseState(BaseModel):
    question: str       # given by user -- graph.invoke()
    content: str = ""   # by generate_content() | improve_content()
    score: int = 0      # by evaluate_content()
    feedback: str = ""  # by evaluate_content()
    status: str = ""    # by update_status() -- approved | improve
    attempt: int = 0    # by generate_content() = 1, by improve_content() = attempt + 1
    max_attempts: int   # given by user -- graph.invoke()

def generate_content(state: ResponseState):
    print("generate_content() called")
    prompt = f"Topic: {state.question}\nWord limit: 1000 words."
    ai_msg = writer_llm.invoke(prompt)
    return {"content": ai_msg.content, "attempt": 1}

def improve_content(state: ResponseState):
    print("improve_content() called")
    prompt = f"""
        Topic: {state.question}
        Word limit: 1000 words.
        
        Previous Answer: {state.content}
 
        Feedback: {state.feedback}
    """
    ai_msg = writer_llm.invoke(prompt)
    return {"content": ai_msg.content, "attempt": state.attempt+1}

def evaluate_content(state: ResponseState):
    print("evaluate_content() called")
    prompt = f"""
        You are expert evaluator. Evaluate the given content for given question out of 100 marks.
        Return score (1 to 100) and short feedback (possible improvement or remark).

        Question: {state.question}
        Word limit: 1000 words.

        Content: 
        {state.content}
    """
    eval_output = evaluator_llm.invoke(prompt)
    print("evaluate_content() result:", eval_output)
    return {"score": eval_output.marks, "feedback": eval_output.feedback}

def update_status(state: ResponseState):
    print("update_status() called")
    if state.score >= 85:
        return {"status": "approved"}
    return {"status": "improve"}

def check_status(state: ResponseState):
    print("routing fn: check_status() called")
    if state.attempt >= state.max_attempts:
        return "max_limit"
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
    "max_limit": END,
    "rewrite": "improve_content"
})
graph = builder.compile()
graph.get_graph().draw_mermaid_png(output_file_path="graph_v3.png")

question = input("Enter Question: ")
result = graph.invoke({"question": question, "max_attempts": 2})
print(f"Number of Attempts:", result["attempt"], "\n")
print("Final Answer:\n")
print(result["content"], "\n\n")
print("Final Score:", result["score"])
