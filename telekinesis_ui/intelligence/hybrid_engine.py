from intelligence.rule_engine import RuleEngine
from intelligence.ml_model import MLModel

class HybridEngine:
    def __init__(self):
        self.rule = RuleEngine()
        self.ml = MLModel()

    def decide(self, landmarks, features):
        ml_pred, confidence = self.ml.predict(features)

        if confidence > 0.8 and ml_pred is not None:
            return ml_pred

        return self.rule.detect(landmarks)