
import joblib
import pandas as pd
import json
from pathlib import Path

from bedrock_explainer import explain_forecast


# Locate the trained ML model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "retail_model.joblib"


# Load trained model
model = joblib.load(MODEL_PATH)


def generate_retail_forecast(
    lag_7_sales,
    lag_28_sales,
    discount_percentage,
    is_promotion,
    day_of_week
):

    # Validate inputs
    if lag_7_sales <= 0 or lag_28_sales < 0:
        raise ValueError("Historical sales cannot be negative.")

    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100.")

    if is_promotion not in [0, 1]:
        raise ValueError("Promotion must be 0 or 1.")

    if not 0 <= day_of_week <= 6:
        raise ValueError("Day of week must be between 0 and 6.")

    # Prepare ML model input
    input_data = pd.DataFrame([{
        "lag_7_sales": lag_7_sales,
        "lag_28_sales": lag_28_sales,
        "discount_percentage": discount_percentage,
        "is_promotion": is_promotion,
        "day_of_week": day_of_week
    }])

    # Generate numerical forecast
    predicted_sales = float(model.predict(input_data)[0])

    predicted_sales = max(0, predicted_sales)

    # Generate explanation using Amazon Bedrock
    explanation = explain_forecast(
        historical_sales=lag_7_sales,
        predicted_sales=predicted_sales,
        discount=discount_percentage,
        promotion="Yes" if is_promotion == 1 else "No"
    )

    # Combine numerical forecast and explanation
    result = {
        "historical_sales": lag_7_sales,
        "predicted_sales": round(predicted_sales, 2),
        "discount_percentage": discount_percentage,
        "promotion": "Yes" if is_promotion == 1 else "No",
        "ai_explanation": explanation
    }

    return result


if __name__ == "__main__":

    try:
        forecast = generate_retail_forecast(
            lag_7_sales=120,
            lag_28_sales=115,
            discount_percentage=10,
            is_promotion=1,
            day_of_week=1
        )

        print("\nRETAIL DEMAND FORECASTING AI ASSISTANT\n")
        print(json.dumps(forecast, indent=4))

        print("\nML FORECAST: SUCCESS")
        print("BEDROCK EXPLANATION: SUCCESS")

    except Exception as error:
        print("Application error:", error)
