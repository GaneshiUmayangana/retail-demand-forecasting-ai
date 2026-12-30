import boto3

BUCKET_NAME = "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"

s3 = boto3.client("s3", region_name="ap-south-1")

try:
    response = s3.list_objects_v2(Bucket=BUCKET_NAME)

    print("S3 connection successful!")

    for obj in response.get("Contents", []):
        print("File:", obj["Key"])

except Exception as e:
    print("S3 connection failed!")
    print(e)