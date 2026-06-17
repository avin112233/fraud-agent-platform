class GeoAgent:

    def analyze(self, txn):

        risk_score = 0
        reasons = []

        if txn["country"] != txn["ip_country"]:
            risk_score += 0.7
            reasons.append("Country and IP country mismatch detected")

        if txn["ip_country"] in ["Nigeria", "Russia", "China"]:
            risk_score += 0.3
            reasons.append("IP country belongs to high-risk region")

        return {
            "agent": "GeoAgent",
            "risk_score": min(risk_score, 1.0),
            "reasons": reasons
        }