import pandas as pd
import json

from app.orchestrator import FraudOrchestrator
from app.explainability_agent import ExplainabilityAgent
from app.compliance_agent import ComplianceAgent
from app.action_agent import ActionAgent
from app.sqlite_audit_logger import SQLiteAuditLogger


df = pd.read_csv("data/raw_transactions.csv")

txn = df.iloc[2]

orchestrator = FraudOrchestrator()
investigation_result = orchestrator.investigate(txn)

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
audit_logger.log(txn, investigation_result)

print("\nFINAL FRAUD INVESTIGATION RESULT\n")
print(json.dumps(investigation_result, indent=4))