import boto3
import sagemaker

region = "ap-south-1"

boto_session = boto3.Session(region_name=region)

sagemaker_session = sagemaker.Session(
    boto_session=boto_session
)

bucket = sagemaker_session.default_bucket()

print("AWS connection successful!")
print("Region:", region)
print("S3 Bucket:", bucket)