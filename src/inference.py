
import os
import json
import joblib
import pandas as pd
import numpy as np
from io import StringIO


# 1. Load trained model
def model_fn(model_dir):

    model_path = os.path.join(
        model_dir,
        "retail_model.joblib"
    )

    model = joblib.load(model_path)

    print("Retail forecasting model loaded successfully!")

    return model


# 2. Read incoming prediction data
def input_fn(request_body, content_type):

    if content_type == "text/csv":

        data = pd.read_csv(
            StringIO(request_body),
            header=None
        )

        data.columns = [
            "lag_7_sales",
            "lag_28_sales",
            "discount_percentage",
            "is_promotion",
            "day_of_week"
        ]

    elif content_type == "application/json":

        input_data = json.loads(request_body)

        if isinstance(input_data, dict):
            input_data = input_data.get("instances", [input_data])

        data = pd.DataFrame(input_data)

    else:
        raise ValueError(
            f"Unsupported content type: {content_type}"
        )

    required_features = [
        "lag_7_sales",
        "lag_28_sales",
        "discount_percentage",
        "is_promotion",
        "day_of_week"
    ]

    missing_features = [
        feature for feature in required_features
        if feature not in data.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing features: {missing_features}"
        )

    data = data[required_features]

    if data.isnull().any().any():
        raise ValueError("Input contains missing values.")

    if not np.isfinite(data.to_numpy(dtype=float)).all():
        raise ValueError("Input contains invalid numeric values.")

    return data


# 3. Generate predictions
def predict_fn(input_data, model):

    predictions = model.predict(input_data)

    predictions = np.maximum(predictions, 0)

    return predictions


# 4. Format prediction output
def output_fn(prediction, accept):

    if accept == "application/json":

        response = {
            "predicted_sales": prediction.tolist()
        }

        return json.dumps(response), accept

    elif accept == "text/csv":

        response = "\n".join(
            str(round(float(value), 2))
            for value in prediction
        )

        return response, accept

    else:
        raise ValueError(
            f"Unsupported accept type: {accept}"
        )
