
import boto3

REGION = "ap-south-1"

GROUP_NAME = "RetailDemandForecastingModelGroup"

MODEL_DATA_URL = (
    "s3://ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3/"
    "models/model.tar.gz"
)

# SageMaker Scikit-learn 1.9-0 inference image
IMAGE_URI = (
    "683313688378.dkr.ecr.ap-south-1.amazonaws.com/"
    "sagemaker-scikit-learn:1.9-0-cpu-py3"
)

sagemaker = boto3.client("sagemaker", region_name=REGION)

try:
    response = sagemaker.create_model_package(
        ModelPackageGroupName=GROUP_NAME,
        ModelPackageDescription=(
            "Retail demand forecasting Random Forest model "
            "using Scikit-learn 1.9.0"
        ),
        ModelApprovalStatus="PendingManualApproval",
        InferenceSpecification={
            "Containers": [
                {
                    "Image": IMAGE_URI,
                    "ModelDataUrl": MODEL_DATA_URL
                }
            ],
            "SupportedContentTypes": ["application/json"],
            "SupportedResponseMIMETypes": ["application/json"],
            "SupportedRealtimeInferenceInstanceTypes": [
                "ml.m5.large"
            ]
        }
    )

    print("Model registration submitted successfully!")
    print("Model Package ARN:", response["ModelPackageArn"])

except Exception as error:
    print("Model registration failed:", error)
