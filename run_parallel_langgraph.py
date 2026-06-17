import pandas as pd
import json

from app.parallel_langgraph_workflow import build_parallel_fraud_graph


df = pd.read_csv("data/raw_transactions.csv")

txn = df.iloc[2].to_dict()

initial_state = {
    "txn": txn,
    "results": [],
    "risk_score": 0.0,
    "decision": "",
    "explanation": "",
    "compliance": {},
    "action": {}
}

graph = build_parallel_fraud_graph()

final_state = graph.invoke(initial_state)

print("\nPARALLEL LANGGRAPH FRAUD INVESTIGATION RESULT\n")

print(json.dumps(final_state, indent=4, default=str))