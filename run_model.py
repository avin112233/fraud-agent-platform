import pandas as pd
from app.model_predictor import ModelPredictor

df = pd.read_csv("data/raw_transactions.csv")

txn = df.iloc[2].to_dict()

predictor = ModelPredictor()

result = predictor.predict(txn)

print(result)