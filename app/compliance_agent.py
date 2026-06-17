class ComplianceAgent:

    def validate(self, investigation_result):

        explanation = investigation_result.get(
            "explanation", ""
        )

        checks = {
            "has_explanation": len(explanation) > 20,
            "has_risk_score": investigation_result["risk_score"] > 0,
            "has_decision": investigation_result["decision"]
            in ["APPROVE", "MANUAL_REVIEW", "BLOCK"]
        }

        passed = all(checks.values())

        return {
            "agent": "ComplianceAgent",
            "status": "PASS" if passed else "FAIL",
            "checks": checks
        }