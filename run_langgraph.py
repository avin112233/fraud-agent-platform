import pandas as pd
import json

from app.langgraph_workflow import build_fraud_graph


# Load transaction data
df = pd.read_csv("data/raw_transactions.csv")

# Pick fraud transaction
txn = df.iloc[2].to_dict()

# Initial LangGraph state
initial_state = {
    "txn": txn,
    "results": [],
    "risk_score": 0.0,
    "decision": "",
    "explanation": "",
     "compliance": {},
    "action": {}
}

# Build graph
graph = build_fraud_graph()

# Execute graph
final_state = graph.invoke(initial_state)

print("\nLANGGRAPH FRAUD INVESTIGATION RESULT\n")

print(json.dumps(final_state, indent=4))