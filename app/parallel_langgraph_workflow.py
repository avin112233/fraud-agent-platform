from langgraph.graph import StateGraph, END

from app.fraud_state import FraudState
from app.transaction_agent import TransactionAgent
from app.behavioral_agent import BehavioralAgent
from app.device_agent import DeviceAgent
from app.geo_agent import GeoAgent
from app.graph_agent import GraphAgent
from app.ml_model_agent import MLModelAgent
from app.ml_explainability_agent import MLExplainabilityAgent
from app.explainability_agent import ExplainabilityAgent
from app.compliance_agent import ComplianceAgent
from app.action_agent import ActionAgent


def transaction_node(state: FraudState):
    result = TransactionAgent().analyze(state["txn"])
    return {"results": [result]}


def behavioral_node(state: FraudState):
    result = BehavioralAgent().analyze(state["txn"])
    return {"results": [result]}


def device_node(state: FraudState):
    result = DeviceAgent().analyze(state["txn"])
    return {"results": [result]}


def geo_node(state: FraudState):
    result = GeoAgent().analyze(state["txn"])
    return {"results": [result]}


def graph_node(state: FraudState):
    result = GraphAgent().analyze(state["txn"])
    return {"results": [result]}


def ml_model_node(state: FraudState):
    result = MLModelAgent().analyze(state["txn"])
    return {"results": [result]}


def decision_node(state: FraudState):
    agent_scores = [
        result["risk_score"]
        for result in state["results"]
        if result["agent"] != "MLModelAgent"
    ]

    ml_scores = [
        result["risk_score"]
        for result in state["results"]
        if result["agent"] == "MLModelAgent"
    ]

    agent_score = sum(agent_scores) / len(agent_scores)
    ml_score = ml_scores[0] if ml_scores else 0

    final_score = round(
        (0.70 * agent_score) + (0.30 * ml_score),
        2
    )

    if final_score >= 0.70:
        decision = "BLOCK"
    elif final_score >= 0.40:
        decision = "MANUAL_REVIEW"
    else:
        decision = "APPROVE"

    return {
        "risk_score": final_score,
        "decision": decision
    }


def ml_explainability_node(state: FraudState):

    ml_result = None

    for result in state["results"]:
        if result["agent"] == "MLModelAgent":
            ml_result = result
            break

    if ml_result is None:
        return {"ml_explanation": {}}

    explanation = MLExplainabilityAgent().explain(
        state["txn"],
        ml_result
    )

    return {
        "ml_explanation": explanation
    }


def explainability_node(state: FraudState):
    reasons = []

    for result in state["results"]:
        reasons.extend(result["reasons"])

    if state.get("ml_explanation"):
        reasons.extend(
            state["ml_explanation"].get(
                "ml_explanations",
                []
            )
        )

    investigation_result = {
        "decision": state["decision"],
        "risk_score": state["risk_score"],
        "reasons": reasons
    }

    explanation = ExplainabilityAgent().generate(
        investigation_result
    )

    return {
        "explanation": explanation["explanation"]
    }


def compliance_node(state: FraudState):
    investigation_result = {
        "decision": state["decision"],
        "risk_score": state["risk_score"],
        "explanation": state["explanation"]
    }

    compliance = ComplianceAgent().validate(
        investigation_result
    )

    return {
        "compliance": compliance
    }


def action_node(state: FraudState):
    investigation_result = {
        "decision": state["decision"],
        "risk_score": state["risk_score"]
    }

    action = ActionAgent().recommend(
        investigation_result
    )

    return {
        "action": action
    }


def build_parallel_fraud_graph():

    graph = StateGraph(FraudState)

    graph.add_node("transaction_agent", transaction_node)
    graph.add_node("behavioral_agent", behavioral_node)
    graph.add_node("device_agent", device_node)
    graph.add_node("geo_agent", geo_node)
    graph.add_node("graph_agent", graph_node)
    graph.add_node("ml_model_agent", ml_model_node)
    graph.add_node("decision", decision_node)
    graph.add_node("ml_explainability", ml_explainability_node)
    graph.add_node("explainability", explainability_node)
    graph.add_node("compliance", compliance_node)
    graph.add_node("action", action_node)

    graph.set_entry_point("transaction_agent")

    graph.add_edge("transaction_agent", "behavioral_agent")
    graph.add_edge("transaction_agent", "device_agent")
    graph.add_edge("transaction_agent", "geo_agent")
    graph.add_edge("transaction_agent", "graph_agent")
    graph.add_edge("transaction_agent", "ml_model_agent")

    graph.add_edge("behavioral_agent", "decision")
    graph.add_edge("device_agent", "decision")
    graph.add_edge("geo_agent", "decision")
    graph.add_edge("graph_agent", "decision")
    graph.add_edge("ml_model_agent", "decision")

    graph.add_edge("decision", "ml_explainability")
    graph.add_edge("ml_explainability", "explainability")
    graph.add_edge("explainability", "compliance")
    graph.add_edge("compliance", "action")
    graph.add_edge("action", END)

    return graph.compile()