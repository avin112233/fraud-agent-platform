import pandas as pd  # type: ignore

df = pd.read_csv("data/raw_transactions.csv")

print(df.head())