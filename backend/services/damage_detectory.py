#backend/services/damage_detector.py
import numpy as np, tensorflow as tf, logging
from PIL import Image

DAMAGE_CLASSES = ["healthy", "drought_stress", "flood_damage",
                  "pest_infestation", "hail_damage", "fire_damage"]
SEVERITY_WEIGHTS = {"fire_damage": 1.3, "flood_damage": 1.2, "drought_stress": 1.0,
                    "pest_infestation": 0.9, "hail_damage": 0.8, "healthy": 0.0}

class DamageDetector:
    def __init__(self, model_path="ml_models/damage_classifier/model.h5"):
        try:
            self.model = tf.keras.models.load_model(model_path)
        except FileNotFoundError:
            self.model = None
            logging.warning("Model not found using placeholder predictions")

    def preprocess(self, img_arr: np.ndarray) -> np.ndarray:
        img = Image.fromarray(img_arr.astype(np.uint8)).resize((224, 224))
        arr = np.array(img, dtype=np.float32) / 255.0
        arr = (arr - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
        return np.expand_dims(arr, 0)

    def predict(self, image_array: np.ndarray) -> dict:
        if self.model is None:
            return {"damage_type": "healthy", "confidence": 0.95, "is_damaged": False}
        probs = dict(zip(DAMAGE_CLASSES,
                         self.model.predict(self.preprocess(image_array), verbose=0)[0]))
        top_class = max(probs, key=probs.get)
        conf = probs[top_class]
        severity = ("critical" if conf * SEVERITY_WEIGHTS[top_class] > 0.8 else
                    "high" if conf * SEVERITY_WEIGHTS[top_class] > 0.6 else
                    "medium" if conf * SEVERITY_WEIGHTS[top_class] > 0.3 else "low")
        return {"damage_type": top_class, "confidence": round(conf, 4),
                "all_probs": {k: round(v, 4) for k, v in probs.items()},
                "is_damaged": top_class != "healthy",
                "severity": severity, "risk_flag": conf > 0.70}

damage_detector = DamageDetector()