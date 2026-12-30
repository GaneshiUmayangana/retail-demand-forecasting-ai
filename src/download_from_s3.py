import boto3
import os

BUCKET_NAME = "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"
FILE_NAME = "retail_sales.csv"
LOCAL_PATH = "data/retail_sales_from_s3.csv"

s3 = boto3.client("s3", region_name="ap-south-1")

os.makedirs("data", exist_ok=True)

s3.download_file(
    BUCKET_NAME,
    FILE_NAME,
    LOCAL_PATH
)

print("Dataset downloaded successfully!")
print("Saved at:", LOCAL_PATH)