from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

class LoanState(BaseModel):
    name: str
    amount: int|float
    credit_score: int|float
    decision: str | None = None # updated by the nodes
    remarks: str | None = None # updated by the nodes

# if credit_score >= 750, approve the loan
# if 750 > credit_score >= 650, manual review the loan
# if credit_score < 650, reject the loan

def approve_loan(state: LoanState):
    return {"decision": "approved", "remarks": "Very good credit score"}

def reject_loan(state: LoanState):
    return {"decision": "rejected", "remarks": "Poor credit score"}

def manual_review(state: LoanState):
    return {"decision": "review", "remarks": "Review manually"}

# routing fn is not the graph node -- not passed to builder.add_node()
def route_loan_appln(state: LoanState):
    if state.credit_score >= 750:
        return "approve"
    if state.credit_score >= 650:
        return "review"
    return "reject"

builder = StateGraph(LoanState)
builder.add_node(approve_loan)
builder.add_node(manual_review)
builder.add_node(reject_loan)
builder.add_edge("approve_loan", END)
builder.add_edge("manual_review", END)
builder.add_edge("reject_loan", END)
builder.add_conditional_edges(START, route_loan_appln, {
    "approve": "approve_loan",
    "review": "manual_review",
    "reject": "reject_loan"
})
graph = builder.compile()

name = input("enter name: ")
loan_amt = float(input("enter loan amount: "))
credit = float(input("enter credit score: "))
result = graph.invoke(LoanState(name=name, amount=loan_amt, credit_score=credit))
print("Loan status:", result["decision"])
print("Remark:", result["remarks"])
