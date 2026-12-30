
import boto3
from pathlib import Path

REGION = "ap-south-1"

BUCKET_NAME = (
    "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"
)

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "sagemaker"
    / "model.tar.gz"
)

s3 = boto3.client("s3", region_name=REGION)

try:
    s3.upload_file(
        str(MODEL_PATH),
        BUCKET_NAME,
        "models/model.tar.gz"
    )

    print("Model archive uploaded successfully!")

except Exception as error:
    print("Upload failed:", error)
