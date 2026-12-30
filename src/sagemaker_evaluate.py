import os
import json
import tarfile
import glob

MAE_THRESHOLD = 20
RMSE_THRESHOLD = 25

model_dir = "/opt/ml/processing/model"
output_dir = "/opt/ml/processing/evaluation"

os.makedirs(output_dir, exist_ok=True)

# Find SageMaker model artifact
model_files = glob.glob(
    os.path.join(model_dir, "*.tar.gz")
)

if not model_files:
    raise FileNotFoundError("Model artifact not found.")

# Extract model artifact
with tarfile.open(model_files[0], "r:gz") as tar:
    tar.extractall(model_dir)

# Read metrics
metrics_path = os.path.join(model_dir, "metrics.json")

with open(metrics_path, "r") as file:
    metrics = json.load(file)

mae = metrics["mae"]
rmse = metrics["rmse"]

approved = (
    mae <= MAE_THRESHOLD
    and rmse <= RMSE_THRESHOLD
)

result = {
    "metrics": metrics,
    "approved": approved
}

# Save evaluation report
with open(
    os.path.join(output_dir, "evaluation.json"),
    "w"
) as file:
    json.dump(result, file, indent=4)

print("MAE:", mae)
print("RMSE:", rmse)
print("Approved:", approved)