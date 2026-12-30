
import boto3
import json
import re
from pii_protection import mask_pii

REGION = "ap-south-1"
MODEL_ID = "apac.amazon.nova-lite-v1:0"

bedrock = boto3.client(
    "bedrock-runtime",
    region_name=REGION
)


def explain_forecast(
    historical_sales,
    predicted_sales,
    discount,
    promotion
):
    # Validate input
    if historical_sales <= 0:
        raise ValueError("Historical sales must be greater than zero.")

    if predicted_sales < 0:
        raise ValueError("Predicted sales cannot be negative.")

    if not 0 <= discount <= 100:
        raise ValueError("Discount must be between 0 and 100.")

    # Calculate percentage change
    percentage_change = (
        (predicted_sales - historical_sales)
        / historical_sales
    ) * 100

    # Create prompt
    prompt = f"""
You are a professional retail demand forecasting assistant.

Analyse the following forecast information:

Historical sales: {historical_sales} units
Predicted sales: {predicted_sales} units
Discount: {discount}%
Promotion: {promotion}
Percentage change: {percentage_change:.2f}%

Return ONLY a valid JSON object with these exact keys:

{{
    "forecast_summary": "Explain the forecast change.",
    "percentage_change": {percentage_change:.2f},
    "promotion_impact": "Explain the possible promotion impact without claiming causation.",
    "inventory_recommendation": "Give practical inventory recommendations.",
    "risk_level": "Low, Medium, or High"
}}

Rules:
- Do not include Markdown or code fences.
- Do not claim that a promotion caused the sales change.
- Do not invent additional sales data or uplift percentages.
- Treat predicted sales as the final forecast.
- Use clear business language.
- Base recommendations on the supplied values.
"""

    # PII protection BEFORE sending to Bedrock
    protected_prompt = mask_pii(prompt)

    # Invoke Amazon Bedrock (without Guardrail)
    response = bedrock.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [
                    {"text": protected_prompt}
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 800,
            "temperature": 0.2
        }
    )

    answer = response["output"]["message"]["content"][0]["text"]

    # Extract JSON
    match = re.search(r"\{.*\}", answer, re.DOTALL)

    if not match:
        raise ValueError("Bedrock did not return valid JSON.")

    result = json.loads(match.group())

    # Validate required fields
    required_fields = [
        "forecast_summary",
        "percentage_change",
        "promotion_impact",
        "inventory_recommendation",
        "risk_level"
    ]

    for field in required_fields:
        if field not in result:
            raise ValueError(f"Missing JSON field: {field}")

    # Validate field types
    for field in [
        "forecast_summary",
        "promotion_impact",
        "inventory_recommendation"
    ]:
        if not isinstance(result[field], str):
            raise ValueError(f"{field} must be a string.")

    if not isinstance(result["percentage_change"], (int, float)):
        raise ValueError("Percentage change must be numeric.")

    if result["risk_level"] not in ["Low", "Medium", "High"]:
        raise ValueError("Invalid risk level.")

    # Keep Python's calculation authoritative
    result["percentage_change"] = round(percentage_change, 2)

    return result


if __name__ == "__main__":
    try:
        result = explain_forecast(
            historical_sales=115,
            predicted_sales=119,
            discount=10,
            promotion="Yes"
        )

        print("\nRETAIL FORECAST EXPLANATION\n")
        print(json.dumps(result, indent=4))

        print("\nPII PROTECTION: APPLIED")
        print("JSON VALIDATION: PASSED")

    except (ValueError, json.JSONDecodeError) as error:
        print("Validation error:", error)

    except Exception as error:
        print("Bedrock error:", error)
