from pydantic import BaseModel


class TransactionEvent(BaseModel):
    transaction_id: str
    amount: float
    time: float
    v1: float
    v2: float
    v3: float
    v4: float
    v5: float
    v6: float
    v7: float
    v8: float
    v9: float
    v10: float

class FraudResponse(BaseModel):
    risk_score: float
    risk_band: str
