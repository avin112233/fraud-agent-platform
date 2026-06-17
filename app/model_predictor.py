import joblib
import pandas as pd


class ModelPredictor:

    def __init__(self):
        self.model = joblib.load("models/fraud_model.pkl")
        self.encoders = joblib.load("models/encoders.pkl")
        self.features = joblib.load("models/features.pkl")

    def predict(self, txn):

        txn_df = pd.DataFrame([txn])

        for col, encoder in self.encoders.items():
            if txn_df[col].iloc[0] in encoder.classes_:
                txn_df[col] = encoder.transform(txn_df[col])
            else:
                txn_df[col] = -1

        X = txn_df[self.features]

        fraud_probability = self.model.predict_proba(X)[0][1]

        return {
            "agent": "MLModelAgent",
            "ml_risk_score": round(float(fraud_probability), 2)
        }