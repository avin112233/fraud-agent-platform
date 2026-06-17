from langgraph.graph import StateGraph, END

from app.fraud_state import FraudState
from app.transaction_agent import TransactionAgent
from app.behavioral_agent import BehavioralAgent
from app.device_agent import DeviceAgent
from app.geo_agent import GeoAgent
from app.explainability_agent import ExplainabilityAgent
from app.compliance_agent import ComplianceAgent
from app.action_agent import ActionAgent


def transaction_node(state: FraudState):
    agent = TransactionAgent()
    result = agent.analyze(state["txn"])
    state["results"].append(result)
    return state


def behavioral_node(state: FraudState):
    agent = BehavioralAgent()
    result = agent.analyze(state["txn"])
    state["results"].append(result)
    return state


def device_node(state: FraudState):
    agent = DeviceAgent()
    result = agent.analyze(state["txn"])
    state["results"].append(result)
    return state


def geo_node(state: FraudState):
    agent = GeoAgent()
    result = agent.analyze(state["txn"])
    state["results"].append(result)
    return state


def decision_node(state: FraudState):
    total_score = sum(
        result["risk_score"]
        for result in state["results"]
    )

    final_score = round(total_score / len(state["results"]), 2)

    if final_score >= 0.70:
        decision = "BLOCK"
    elif final_score >= 0.40:
        decision = "MANUAL_REVIEW"
    else:
        decision = "APPROVE"

    state["risk_score"] = final_score
    state["decision"] = decision

    return state


def explainability_node(state: FraudState):
    reasons = []

    for result in state["results"]:
        reasons.extend(result["reasons"])

    investigation_result = {
        "decision": state["decision"],
        "risk_score": state["risk_score"],
        "reasons": reasons
    }

    agent = ExplainabilityAgent()
    explanation = agent.generate(investigation_result)

    state["explanation"] = explanation["explanation"]

    return state


def compliance_node(state: FraudState):
    investigation_result = {
        "decision": state["decision"],
        "risk_score": state["risk_score"],
        "explanation": state["explanation"]
    }

    agent = ComplianceAgent()
    compliance = agent.validate(investigation_result)

    state["compliance"] = compliance

    return state


def action_node(state: FraudState):
    investigation_result = {
        "decision": state["decision"],
        "risk_score": state["risk_score"]
    }

    agent = ActionAgent()
    action = agent.recommend(investigation_result)

    state["action"] = action

    return state


def build_fraud_graph():

    graph = StateGraph(FraudState)

    graph.add_node("transaction_agent", transaction_node)
    graph.add_node("behavioral_agent", behavioral_node)
    graph.add_node("device_agent", device_node)
    graph.add_node("geo_agent", geo_node)
    graph.add_node("decision", decision_node)
    graph.add_node("explainability", explainability_node)
    graph.add_node("compliance", compliance_node)
    graph.add_node("action", action_node)

    graph.set_entry_point("transaction_agent")

    graph.add_edge("transaction_agent", "behavioral_agent")
    graph.add_edge("behavioral_agent", "device_agent")
    graph.add_edge("device_agent", "geo_agent")
    graph.add_edge("geo_agent", "decision")
    graph.add_edge("decision", "explainability")
    graph.add_edge("explainability", "compliance")
    graph.add_edge("compliance", "action")
    graph.add_edge("action", END)

    return graph.compile()