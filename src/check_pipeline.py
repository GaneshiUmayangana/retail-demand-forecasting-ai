
import boto3

REGION = "ap-south-1"

EXECUTION_ARN = (
    "arn:aws:sagemaker:ap-south-1:558925517989:"
    "pipeline/RetailDemandForecastingPipeline/execution/sihwix1r4da4"
)

sm_client = boto3.client(
    "sagemaker",
    region_name=REGION
)

# Get overall pipeline execution status
execution = sm_client.describe_pipeline_execution(
    PipelineExecutionArn=EXECUTION_ARN
)

print("Pipeline Status:", execution["PipelineExecutionStatus"])
print("Start Time:", execution.get("CreationTime"))
print("Failure Reason:", execution.get("FailureReason", "None"))

# Get individual step statuses
response = sm_client.list_pipeline_execution_steps(
    PipelineExecutionArn=EXECUTION_ARN
)

print("\n========== PIPELINE STEPS ==========")

for step in response["PipelineExecutionSteps"]:
    print("\nStep:", step["StepName"])
    print("Status:", step["StepStatus"])
    print("Failure Reason:", step.get("FailureReason", "None"))

print("\n===================================")
