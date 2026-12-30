
import os
import json
import tarfile
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


# Processing directories
INPUT_DIR = "/opt/ml/processing/input"
MODEL_DIR = "/opt/ml/processing/model"
OUTPUT_DIR = "/opt/ml/processing/output"

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


# Load dataset
csv_files = [
    file for file in os.listdir(INPUT_DIR)
    if file.endswith(".csv")
]

if not csv_files:
    raise FileNotFoundError("Dataset CSV not found.")

data = pd.read_csv(
    os.path.join(INPUT_DIR, csv_files[0])
)

print("Dataset shape:", data.shape)


# Features and target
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
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Train Random Forest
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=10,
    random_state=42
)

model.fit(X_train, y_train)


# Evaluate model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)


# Save model
joblib.dump(
    model,
    os.path.join(MODEL_DIR, "retail_model.joblib")
)


# Save metrics
metrics = {
    "mae": float(mae),
    "rmse": float(rmse),
    "test_samples": int(len(y_test))
}

with open(
    os.path.join(MODEL_DIR, "metrics.json"),
    "w"
) as file:
    json.dump(metrics, file, indent=4)


# Package model and metrics
archive_path = os.path.join(
    OUTPUT_DIR,
    "model.tar.gz"
)

with tarfile.open(archive_path, "w:gz") as tar:
    tar.add(
        os.path.join(MODEL_DIR, "retail_model.joblib"),
        arcname="retail_model.joblib"
    )

    tar.add(
        os.path.join(MODEL_DIR, "metrics.json"),
        arcname="metrics.json"
    )


print("--------------------------------")
print("PROCESSING TRAINING COMPLETED")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("Model package:", archive_path)
print("--------------------------------")
