class ActionAgent:

    def recommend(self, investigation_result):

        decision = investigation_result["decision"]
        risk_score = investigation_result["risk_score"]

        if decision == "BLOCK":
            recommended_action = "Block transaction and send case to fraud analyst"
            case_priority = "HIGH"

        elif decision == "MANUAL_REVIEW":
            recommended_action = "Hold transaction temporarily and request analyst review"
            case_priority = "MEDIUM"

        else:
            recommended_action = "Approve transaction and continue monitoring"
            case_priority = "LOW"

        return {
            "agent": "ActionAgent",
            "recommended_action": recommended_action,
            "case_priority": case_priority,
            "risk_score": risk_score
        }