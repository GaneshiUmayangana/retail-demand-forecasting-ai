
import boto3

REGION = "ap-south-1"
BUCKET_NAME = "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"
FILE_NAME = "retail_sales.csv"

s3 = boto3.client("s3", region_name=REGION)

try:
    response = s3.list_objects_v2(
        Bucket=BUCKET_NAME,
        Prefix=""
    )

    print("S3 check completed.")

    for obj in response.get("Contents", []):
        print("File found:", obj["Key"])

    if not response.get("Contents"):
        print("Dataset not found in this bucket.")

except Exception as error:
    print("S3 Error:", error)
