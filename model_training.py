import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
data = pd.read_csv(r"C:\Users\pusin\financial_guide_project\financial_guide_project\data\family_dataset.csv")

# Features and label
X = data[['income','rent','groceries','transport','education','entertainment']]
y = data['savings_goal']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save trained model
joblib.dump(model, "budget_model.pkl")

print("✅ Model trained and saved as budget_model.pkl")
