import joblib
import numpy as np

FEATURES = [
    "Time", "Amount",
    "V1", "V2", "V3", "V4", "V5",
    "V6", "V7", "V8", "V9", "V10"
]

class FraudModel:
    def __init__(self):
        self.model = joblib.load("artifacts/fraud_iforest.pkl")
        self.scaler = joblib.load("artifacts/scaler.pkl")

        # Used for risk normalization (freeze after training)
        self.score_min = -0.5
        self.score_max = 0.5

    def predict(self, payload: dict):
        x = np.array([[payload[f] for f in FEATURES]])
        x_scaled = self.scaler.transform(x)

        score = self.model.decision_function(x_scaled)[0]

        risk_score = 1 - (score - self.score_min) / (self.score_max - self.score_min)
        risk_score = float(np.clip(risk_score, 0, 1))

        risk_band = self._risk_band(risk_score)

        return {
            "risk_score": risk_score,
            "risk_band": risk_band
        }

    def _risk_band(self, score: float) -> str:
        if score > 0.8:
            return "HIGH"
        elif score > 0.6:
            return "MEDIUM"
        return "LOW"
