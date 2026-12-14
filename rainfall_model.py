# train_model.py
from sklearn.linear_model import LogisticRegression
import joblib

# Better training data with clearer boundary (e.g., 70%+ => rain likely)
X = [[20], [30], [40], [50], [60], [70], [80], [90], [100]]
y = [0, 0, 0, 0, 0, 1, 1, 1, 1]  # 70+ is rain

model = LogisticRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "rainfall_predictor.pkl")
print("✅ Model retrained and saved.")
