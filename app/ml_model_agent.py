from app.model_predictor import ModelPredictor


class MLModelAgent:

    def __init__(self):
        self.predictor = ModelPredictor()

    def analyze(self, txn):

        prediction = self.predictor.predict(txn)

        ml_score = prediction["ml_risk_score"]

        reasons = []

        if ml_score >= 0.75:
            reasons.append("ML model predicted high fraud probability")

        elif ml_score >= 0.40:
            reasons.append("ML model predicted medium fraud probability")

        else:
            reasons.append("ML model predicted low fraud probability")

        return {
            "agent": "MLModelAgent",
            "risk_score": ml_score,
            "reasons": reasons
        }