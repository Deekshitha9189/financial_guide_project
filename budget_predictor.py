import joblib
import numpy as np

# Load trained model
model = joblib.load("budget_model.pkl")

def predict_savings(income, rent, groceries, transport, education, entertainment):
    features = np.array([[income, rent, groceries, transport, education, entertainment]])
    predicted = model.predict(features)[0]
    return round(predicted, 2)
