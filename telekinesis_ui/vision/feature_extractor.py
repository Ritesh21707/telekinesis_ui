import numpy as np

class FeatureExtractor:
    def get_features(self, landmarks):
        if landmarks is None:
            return None

        features = []
        for lm in landmarks:
            features.extend([lm.x, lm.y])

        return np.array(features)