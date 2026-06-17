from app.transaction_agent import TransactionAgent
from app.behavioral_agent import BehavioralAgent
from app.device_agent import DeviceAgent
from app.geo_agent import GeoAgent


class FraudOrchestrator:

    def __init__(self):

        self.transaction_agent = TransactionAgent()
        self.behavioral_agent = BehavioralAgent()
        self.device_agent = DeviceAgent()
        self.geo_agent = GeoAgent()

    def investigate(self, txn):

        results = []

        results.append(
            self.transaction_agent.analyze(txn)
        )

        results.append(
            self.behavioral_agent.analyze(txn)
        )

        results.append(
            self.device_agent.analyze(txn)
        )

        results.append(
            self.geo_agent.analyze(txn)
        )

        total_score = sum(
            result["risk_score"]
            for result in results
        )

        final_score = round(
            total_score / len(results),
            2
        )

        if final_score >= 0.70:
            decision = "BLOCK"

        elif final_score >= 0.40:
            decision = "MANUAL_REVIEW"

        else:
            decision = "APPROVE"

        reasons = []

        for result in results:
            reasons.extend(
                result["reasons"]
            )

        return {
            "decision": decision,
            "risk_score": final_score,
            "reasons": reasons,
            "agent_results": results
        }