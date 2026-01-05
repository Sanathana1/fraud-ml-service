from kafka import KafkaConsumer
import json
from app.schemas import TransactionEvent

KAFKA_TOPIC = "transaction-created"
BOOTSTRAP_SERVERS = "localhost:9092"


def safe_deserialize(v):
    try:
        return json.loads(v.decode("utf-8"))
    except Exception as e:
        print("kipping invalid Kafka message:", v)
        return None


def start_consumer(fraud_model):
    consumer = KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=BOOTSTRAP_SERVERS,
        group_id="fraud-ml-group",
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        value_deserializer=safe_deserialize
    )

    print("Kafka consumer started for ML service")

    for msg in consumer:
        if msg.value is None:
            continue

        try:
            # 1️⃣ Validate Kafka payload
            event = TransactionEvent(**msg.value)

            # 2️⃣ Map transport → ML features
            model_payload = {
                "Time": event.time,
                "Amount": event.amount,
                "V1": event.v1,
                "V2": event.v2,
                "V3": event.v3,
                "V4": event.v4,
                "V5": event.v5,
                "V6": event.v6,
                "V7": event.v7,
                "V8": event.v8,
                "V9": event.v9,
                "V10": event.v10,
            }

            result = fraud_model.predict(model_payload)

            print(
                "[ML]",
                event.transaction_id,
                "→",
                result
            )

        except Exception as e:
            print("❌ Error processing Kafka message:", msg.value, e)
