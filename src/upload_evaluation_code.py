import boto3

REGION = "ap-south-1"

BUCKET_NAME = (
    "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"
)

s3 = boto3.client("s3", region_name=REGION)

s3.upload_file(
    "src/sagemaker_evaluate.py",
    BUCKET_NAME,
    "sagemaker-code/sagemaker_evaluate.py"
)

print("Evaluation script uploaded successfully!")