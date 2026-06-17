from typing import TypedDict, Annotated
import operator


class FraudState(TypedDict):
    txn: dict
    results: Annotated[list, operator.add]
    risk_score: float
    decision: str
    explanation: str
    compliance: dict
    action: dict
    ml_explanation: dict