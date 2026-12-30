import boto3

REGION = "ap-south-1"

try:
    sagemaker = boto3.client(
        "sagemaker",
        region_name=REGION
    )

    response = sagemaker.list_training_jobs(
        MaxResults=1
    )

    print("SageMaker connection successful!")
    print("Region:", REGION)
    print("SageMaker service is accessible.")

except Exception as e:
    print("SageMaker connection failed!")
    print("Error:", e)