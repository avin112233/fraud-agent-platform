class ExplainabilityAgent:

    def generate(self, investigation_result):

        reasons = investigation_result["reasons"]

        explanation = "Transaction was blocked because: "

        explanation += "; ".join(reasons)

        return {
            "agent": "ExplainabilityAgent",
            "explanation": explanation
        }