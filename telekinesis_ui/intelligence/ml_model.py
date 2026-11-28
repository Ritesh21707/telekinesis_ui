import pickle

class MLModel:
    def __init__(self, model_path="models/gesture_model.pkl"):
        try:
            self.model = pickle.load(open(model_path, "rb"))
        except:
            self.model = None

    def predict(self, features):
        if self.model is None or features is None:
            return None, 0

        pred = self.model.predict([features])[0]
        return pred, 0.9