import sqlite3

from fastapi import FastAPI
from pydantic import BaseModel

from app.orchestrator import FraudOrchestrator
from app.explainability_agent import ExplainabilityAgent
from app.compliance_agent import ComplianceAgent
from app.action_agent import ActionAgent
from app.sqlite_audit_logger import SQLiteAuditLogger
from app.parallel_langgraph_workflow import build_parallel_fraud_graph
from app.pdf_report_generator import PDFReportGenerator


app = FastAPI(title="Multi-Agent Fraud Investigation API")


class TransactionRequest(BaseModel):
    transaction_id: str
    customer_id: str
    amount: float
    merchant: str
    country: str
    city: str
    device: str
    device_id: str
    ip_country: str
    hour: int
    is_new_device: bool
    past_24h_txn_count: int
    avg_customer_amount: float


@app.get("/")
def home():
    return {"message": "Fraud Investigation API is running"}


@app.post("/investigate")
def investigate(txn: TransactionRequest):

    txn_dict = txn.dict()

    orchestrator = FraudOrchestrator()
    investigation_result = orchestrator.investigate(txn_dict)

    explainability_agent = ExplainabilityAgent()
    explanation_result = explainability_agent.generate(investigation_result)
    investigation_result["explanation"] = explanation_result["explanation"]

    compliance_agent = ComplianceAgent()
    compliance_result = compliance_agent.validate(investigation_result)
    investigation_result["compliance"] = compliance_result

    action_agent = ActionAgent()
    action_result = action_agent.recommend(investigation_result)
    investigation_result["action"] = action_result

    audit_logger = SQLiteAuditLogger()
    audit_logger.log(txn_dict, investigation_result)

    return investigation_result


@app.post("/investigate-langgraph")
def investigate_langgraph(txn: TransactionRequest):

    txn_dict = txn.dict()

    initial_state = {
        "txn": txn_dict,
        "results": [],
        "risk_score": 0.0,
        "decision": "",
        "explanation": "",
        "compliance": {},
        "action": {},
        "ml_explanation": {}
    }

    graph = build_parallel_fraud_graph()
    final_state = graph.invoke(initial_state)

    investigation_result = {
        "decision": final_state["decision"],
        "risk_score": final_state["risk_score"],
        "reasons": [
            reason
            for result in final_state["results"]
            for reason in result["reasons"]
        ],
        "agent_results": final_state["results"],
        "explanation": final_state["explanation"],
        "ml_explanation": final_state["ml_explanation"],
        "compliance": final_state["compliance"],
        "action": final_state["action"],
        "workflow_type": "Parallel LangGraph Multi-Agent Workflow"
    }

    audit_logger = SQLiteAuditLogger()
    audit_logger.log(txn_dict, investigation_result)

    pdf_generator = PDFReportGenerator()
    report_path = pdf_generator.generate(txn_dict, investigation_result)

    investigation_result["report_path"] = report_path

    return investigation_result


@app.get("/audit-logs")
def get_audit_logs():

    conn = sqlite3.connect("fraud_audit.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM audit_logs
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]