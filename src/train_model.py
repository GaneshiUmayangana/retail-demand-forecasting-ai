
import pandas as pd
import joblib
import json
import os
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Load dataset
data = pd.read_csv("C:/Users/GaneshiUmayangana/PycharmProjects/PythonProject/data/retail_sales_from_s3.csv")

# Select features and target
features = [
    "lag_7_sales",
    "lag_28_sales",
    "discount_percentage",
    "is_promotion",
    "day_of_week"
]

X = data[features]
y = data["sales_next_week"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,
    random_state=42
)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("Model Evaluation")
print("----------------")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

# Save model
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/retail_model.joblib")

# Save evaluation metrics
metrics = {
    "mae": float(mae),
    "rmse": float(rmse),
    "test_samples": len(y_test)
}

with open("models/metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)

print("Model saved successfully!")
