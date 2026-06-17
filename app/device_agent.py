class DeviceAgent:

    def analyze(self, txn):

        risk_score = 0
        reasons = []

        if txn["is_new_device"] == True:
            risk_score += 0.5
            reasons.append("New device detected")

        if str(txn["device_id"]).endswith("999"):
            risk_score += 0.3
            reasons.append("Device belongs to suspicious cluster")

        return {
            "agent": "DeviceAgent",
            "risk_score": min(risk_score, 1.0),
            "reasons": reasons
        }