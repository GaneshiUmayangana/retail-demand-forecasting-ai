
import boto3

REGION = "ap-south-1"

MODEL_PACKAGE_GROUP = "RetailDemandForecastingModelGroup"

ENDPOINT_NAME = "retail-demand-forecast-endpoint"

sm_client = boto3.client(
    "sagemaker",
    region_name=REGION
)

# Find registered model packages
response = sm_client.list_model_packages(
    ModelPackageGroupName=MODEL_PACKAGE_GROUP,
    SortBy="CreationTime",
    SortOrder="Descending",
    MaxResults=10
)

packages = response.get("ModelPackageSummaryList", [])

if not packages:
    print("No registered models found.")
    print("Run the SageMaker pipeline successfully first.")
    raise SystemExit(1)

latest_package = packages[0]

package_arn = latest_package["ModelPackageArn"]
status = latest_package["ModelApprovalStatus"]

print("Latest model package:", package_arn)
print("Approval status:", status)

if status != "Approved":
    print("Model is not approved for deployment.")
    print("Approve it in SageMaker Model Registry first.")
    raise SystemExit(1)

print("Model is approved and ready for deployment.")
print("Next: create SageMaker model and endpoint.")
