from fastapi import FastAPI
from app.schemas import TransactionEvent, FraudResponse
from app.model import FraudModel
from app.kafka_consumer import start_consumer
import threading
# ✅ CREATE app FIRST
app = FastAPI(title="Fraud Detection ML Service")
# Load ML model ONCE at startup
model = FraudModel()

@app.on_event("startup")
def start_kafka_consumer_on_startup():
    thread = threading.Thread(
        target=start_consumer,
        args=(model,),
        daemon=True
    )
    thread.start()



@app.get("/health")
def health():
    return {"status": "UP"}


@app.post("/score", response_model=FraudResponse)
def score_transaction(event: TransactionEvent):
    """
    Accepts a transaction event and returns
    risk_score + risk_band
    """
    result = model.predict(event.dict())
    return result


