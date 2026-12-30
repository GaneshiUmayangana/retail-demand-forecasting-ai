
import boto3
from botocore.exceptions import ClientError

from sagemaker.session_settings import SessionSettings
from sagemaker.workflow.model_step import ModelStep
from sagemaker.workflow.pipeline import Pipeline
from sagemaker.workflow.pipeline_context import PipelineSession
from sagemaker.workflow.steps import ProcessingStep
from sagemaker.workflow.properties import PropertyFile
from sagemaker.workflow.conditions import ConditionLessThanOrEqualTo
from sagemaker.workflow.condition_step import ConditionStep
from sagemaker.workflow.functions import JsonGet

from sagemaker.sklearn.processing import SKLearnProcessor
from sagemaker.processing import ProcessingInput, ProcessingOutput
from sagemaker.sklearn.model import SKLearnModel


# --------------------------------------------------
# 1. AWS CONFIGURATION
# --------------------------------------------------

REGION = "ap-south-1"

ROLE_ARN = (
    "arn:aws:iam::558925517989:"
    "role/RetailSageMakerExecutionRole"
)

BUCKET_NAME = (
    "ganeshi-retail-demand-ai-2026-4827--aps1-az1--x-s3"
)

INPUT_S3_URI = f"s3://{BUCKET_NAME}/retail_sales.csv"

TRAIN_OUTPUT_URI = f"s3://{BUCKET_NAME}/sagemaker-output/"
EVALUATION_OUTPUT_URI = f"s3://{BUCKET_NAME}/evaluation/"
CODE_LOCATION = f"s3://{BUCKET_NAME}/sagemaker-code/"

PIPELINE_NAME = "RetailDemandForecastingPipeline"
MODEL_PACKAGE_GROUP = "RetailDemandForecastingModelGroup"

# Separate instance types for processing and deployment
PROCESSING_INSTANCE_TYPE = "ml.t3.medium"
INFERENCE_INSTANCE_TYPE = "ml.m5.large"


# --------------------------------------------------
# 2. AWS SESSION
# --------------------------------------------------

boto_session = boto3.Session(region_name=REGION)

s3_client = boto_session.client("s3")

pipeline_session = PipelineSession(
    boto_session=boto_session,
    default_bucket=BUCKET_NAME,
    settings=SessionSettings(
        encrypt_repacked_artifacts=False
    )
)

sm_client = boto_session.client("sagemaker")


# --------------------------------------------------
# 3. UPLOAD PROCESSING SCRIPTS TO S3
# --------------------------------------------------

s3_client.upload_file(
    "src/sagemaker_processing_train.py",
    BUCKET_NAME,
    "sagemaker-code/sagemaker_processing_train.py"
)

s3_client.upload_file(
    "src/sagemaker_evaluate.py",
    BUCKET_NAME,
    "sagemaker-code/sagemaker_evaluate.py"
)

TRAIN_CODE_URI = (
    f"s3://{BUCKET_NAME}/sagemaker-code/"
    "sagemaker_processing_train.py"
)

EVALUATION_CODE_URI = (
    f"s3://{BUCKET_NAME}/sagemaker-code/"
    "sagemaker_evaluate.py"
)

print("Processing scripts uploaded to S3.")


# --------------------------------------------------
# 4. CREATE MODEL PACKAGE GROUP
# --------------------------------------------------

try:
    sm_client.create_model_package_group(
        ModelPackageGroupName=MODEL_PACKAGE_GROUP,
        ModelPackageGroupDescription=(
            "Retail demand forecasting model versions"
        )
    )
    print("Model package group created.")

except ClientError as error:
    error_code = error.response["Error"]["Code"]

    if error_code in ["ResourceInUse", "ValidationException"]:
        print("Model package group already exists.")
    else:
        raise


# --------------------------------------------------
# 5. TRAINING PROCESSING STEP
# --------------------------------------------------

training_processor = SKLearnProcessor(
    framework_version="1.4-2",
    role=ROLE_ARN,
    instance_count=1,
    instance_type=PROCESSING_INSTANCE_TYPE,
    sagemaker_session=pipeline_session
)

step_train = ProcessingStep(
    name="TrainRetailDemandModel",

    step_args=training_processor.run(
        code=TRAIN_CODE_URI,

        inputs=[
            ProcessingInput(
                source=INPUT_S3_URI,
                destination="/opt/ml/processing/input"
            )
        ],

        outputs=[
            ProcessingOutput(
                output_name="model",
                source="/opt/ml/processing/model",
                destination=TRAIN_OUTPUT_URI
            ),

            ProcessingOutput(
                output_name="package",
                source="/opt/ml/processing/output",
                destination=f"{TRAIN_OUTPUT_URI}package/"
            )
        ]
    )
)


# --------------------------------------------------
# 6. MODEL EVALUATION STEP
# --------------------------------------------------

evaluation_processor = SKLearnProcessor(
    framework_version="1.4-2",
    role=ROLE_ARN,
    instance_count=1,
    instance_type=PROCESSING_INSTANCE_TYPE,
    sagemaker_session=pipeline_session
)

evaluation_report = PropertyFile(
    name="EvaluationReport",
    output_name="evaluation",
    path="evaluation.json"
)

step_evaluate = ProcessingStep(
    name="EvaluateRetailDemandModel",

    step_args=evaluation_processor.run(
        code=EVALUATION_CODE_URI,

        inputs=[
            ProcessingInput(
                source=(
                    step_train
                    .properties
                    .ProcessingOutputConfig
                    .Outputs["package"]
                    .S3Output
                    .S3Uri
                ),
                destination="/opt/ml/processing/model"
            )
        ],

        outputs=[
            ProcessingOutput(
                output_name="evaluation",
                source="/opt/ml/processing/evaluation",
                destination=EVALUATION_OUTPUT_URI
            )
        ]
    ),

    property_files=[evaluation_report]
)


# --------------------------------------------------
# 7. MODEL REGISTRATION
# --------------------------------------------------

model = SKLearnModel(
    model_data=(
        step_train
        .properties
        .ProcessingOutputConfig
        .Outputs["package"]
        .S3Output
        .S3Uri
    ),

    role=ROLE_ARN,
    entry_point="inference.py",
    source_dir="src",
    framework_version="1.4-2",
    sagemaker_session=pipeline_session,
    code_location=CODE_LOCATION
)

step_register = ModelStep(
    name="RegisterRetailDemandModel",

    step_args=model.register(
        content_types=["text/csv"],
        response_types=["text/csv"],
        inference_instances=[INFERENCE_INSTANCE_TYPE],
        transform_instances=[INFERENCE_INSTANCE_TYPE],
        model_package_group_name=MODEL_PACKAGE_GROUP,
        approval_status="PendingManualApproval"
    )
)


# --------------------------------------------------
# 8. MODEL QUALITY CHECK
# --------------------------------------------------

step_condition = ConditionStep(
    name="CheckModelEvaluation",

    conditions=[
        ConditionLessThanOrEqualTo(
            left=JsonGet(
                step_name=step_evaluate.name,
                property_file=evaluation_report,
                json_path="metrics.mae"
            ),
            right=20
        ),

        ConditionLessThanOrEqualTo(
            left=JsonGet(
                step_name=step_evaluate.name,
                property_file=evaluation_report,
                json_path="metrics.rmse"
            ),
            right=25
        )
    ],

    if_steps=[step_register],
    else_steps=[]
)


# --------------------------------------------------
# 9. CREATE AND UPDATE PIPELINE
# --------------------------------------------------

pipeline = Pipeline(
    name=PIPELINE_NAME,

    steps=[
        step_train,
        step_evaluate,
        step_condition
    ],

    sagemaker_session=pipeline_session
)

pipeline.upsert(role_arn=ROLE_ARN)

print("Pipeline definition updated successfully!")
