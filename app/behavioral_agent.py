class BehavioralAgent:

    def analyze(self, txn):

        risk_score = 0
        reasons = []

        amount_ratio = txn["amount"] / txn["avg_customer_amount"]

        if amount_ratio > 10:
            risk_score += 0.5
            reasons.append("Spending is more than 10x normal behavior")

        if txn["past_24h_txn_count"] > 5:
            risk_score += 0.3
            reasons.append("Customer activity is higher than normal behavior")

        if txn["merchant"] in ["Crypto Exchange", "Electronics Store"]:
            risk_score += 0.2
            reasons.append("Merchant category has higher fraud risk")

        return {
            "agent": "BehavioralAgent",
            "risk_score": min(risk_score, 1.0),
            "reasons": reasons
        }