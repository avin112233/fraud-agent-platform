class MLExplainabilityAgent:

    def explain(self, txn, ml_result):

        ml_score = ml_result["risk_score"]

        explanations = []

        amount_ratio = txn["amount"] / txn["avg_customer_amount"]

        if amount_ratio > 10:
            explanations.append(
                "ML model likely increased risk because transaction amount is more than 10x customer average"
            )

        if txn["is_new_device"]:
            explanations.append(
                "ML model likely increased risk because transaction came from a new device"
            )

        if txn["country"] != txn["ip_country"]:
            explanations.append(
                "ML model likely increased risk because transaction country and IP country are different"
            )

        if txn["past_24h_txn_count"] > 10:
            explanations.append(
                "ML model likely increased risk because transaction velocity is high"
            )

        if txn["hour"] < 5:
            explanations.append(
                "ML model likely increased risk because transaction happened at unusual hours"
            )

        if not explanations:
            explanations.append(
                "ML model did not find strong fraud-driving signals"
            )

        return {
            "agent": "MLExplainabilityAgent",
            "ml_risk_score": ml_score,
            "ml_explanations": explanations
        }