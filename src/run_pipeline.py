import boto3

REGION = "ap-south-1"
PIPELINE_NAME = "RetailDemandForecastingPipeline"

sm_client = boto3.client(
    "sagemaker",
    region_name=REGION
)

response = sm_client.start_pipeline_execution(
    PipelineName=PIPELINE_NAME
)

print("Pipeline execution started!")
print("Execution ARN:", response["PipelineExecutionArn"])