
import os
import glob
import json
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# SageMaker directories
input_dir = os.environ.get(
    "SM_CHANNEL_TRAIN",
    "data"
)

model_dir = os.environ.get(
    "SM_MODEL_DIR",
    "models/sagemaker"
)

output_dir = os.environ.get(
    "SM_OUTPUT_DATA_DIR",
    "models/sagemaker"
)

os.makedirs(model_dir, exist_ok=True)
os.makedirs(output_dir, exist_ok=True)

# Find dataset
csv_files = glob.glob(os.path.join(input_dir, "*.csv"))

if not csv_files:
    raise FileNotFoundError(
        f"No CSV dataset found in {input_dir}"
    )

data = pd.read_csv(csv_files[0])

print("Dataset loaded:", csv_files[0])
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

# Predictions
predictions = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

print("Model Evaluation")
print("----------------")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

# Save model in SageMaker model directory
joblib.dump(
    model,
    os.path.join(model_dir, "retail_model.joblib")
)

# Save evaluation metrics
metrics = {
    "mae": float(mae),
    "rmse": float(rmse),
    "test_samples": int(len(y_test))
}

# Save metrics in both directories
for directory in [model_dir, output_dir]:
    with open(
        os.path.join(directory, "metrics.json"),
        "w"
    ) as f:
        json.dump(metrics, f, indent=4)

print("Metrics saved successfully!")
