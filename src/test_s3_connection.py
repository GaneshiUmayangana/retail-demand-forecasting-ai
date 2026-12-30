
import boto3
from botocore.config import Config

REGION = "ap-south-1"

session = boto3.Session(region_name=REGION)

s3 = session.client(
    "s3",
    region_name=REGION,
    config=Config(
        connect_timeout=30,
        read_timeout=60,
        retries={
            "max_attempts": 5,
            "mode": "standard"
        }
    )
)

try:
    response = s3.list_buckets()
    print("S3 connection successful!")

    for bucket in response.get("Buckets", []):
        print(bucket["Name"])

except Exception as error:
    print("S3 connection failed:")
    print(error)
