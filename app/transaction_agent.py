class TransactionAgent:

    def analyze(self, txn):

        risk_score = 0
        reasons = []

        # Amount anomaly

        if txn["amount"] > txn["avg_customer_amount"] * 5:
            risk_score += 0.4
            reasons.append(
                "Transaction amount significantly higher than customer average"
            )

        # High velocity

        if txn["past_24h_txn_count"] > 10:
            risk_score += 0.3
            reasons.append(
                "High transaction velocity detected"
            )

        # Night activity

        if txn["hour"] < 5:
            risk_score += 0.2
            reasons.append(
                "Transaction occurred during unusual hours"
            )

        return {
            "agent": "TransactionAgent",
            "risk_score": min(risk_score, 1.0),
            "reasons": reasons
        }