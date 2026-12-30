import tarfile
import os

MODEL_FILE = "models/retail_model.joblib"
OUTPUT_FILE = "models/model.tar.gz"

if not os.path.exists(MODEL_FILE):
    raise FileNotFoundError("Trained model not found. Run train_model.py first.")

with tarfile.open(OUTPUT_FILE, "w:gz") as tar:
    tar.add(MODEL_FILE, arcname="retail_model.joblib")

print("Model packaged successfully!")
print("Package location:", OUTPUT_FILE)