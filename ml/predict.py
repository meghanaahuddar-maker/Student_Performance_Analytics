import joblib
import numpy as np
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "best_model.pkl")
encoder = joblib.load(BASE_DIR / "label_encoder.pkl")
def predict_grade(
    mathematics,
    science,
    social_science,
    computer,
    english
):
    features = np.array([[
        mathematics,
        science,
        social_science,
        computer,
        english
    ]])
    prediction = model.predict(features)
    grade = encoder.inverse_transform(prediction)
    return grade[0]