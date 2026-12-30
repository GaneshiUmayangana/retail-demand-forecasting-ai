import boto3
import os

BUCKET_NAME = "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"

LOCAL_FILE = "models/model.tar.gz"
S3_KEY = "models/model.tar.gz"

if not os.path.exists(LOCAL_FILE):
    raise FileNotFoundError("Model package not found!")

s3 = boto3.client("s3", region_name="ap-south-1")

s3.upload_file(LOCAL_FILE, BUCKET_NAME, S3_KEY)

print("Model uploaded successfully!")
print("S3 location:", f"s3://{BUCKET_NAME}/{S3_KEY}")