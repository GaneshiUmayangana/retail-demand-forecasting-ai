
import os
import json

from inference import (
    model_fn,
    input_fn,
    predict_fn,
    output_fn
)

# Load locally trained model
model_dir = os.path.join(
    os.path.dirname(__file__),
    "models"
)

model = model_fn(model_dir)

# Sample retail data
sample_data = {
    "instances": [
        {
            "lag_7_sales": 120,
            "lag_28_sales": 115,
            "discount_percentage": 10,
            "is_promotion": 1,
            "day_of_week": 1
        }
    ]
}

# Prepare input
request_body = json.dumps(sample_data)

input_data = input_fn(
    request_body,
    "application/json"
)

# Generate forecast
predictions = predict_fn(
    input_data,
    model
)

# Format output
result, content_type = output_fn(
    predictions,
    "application/json"
)

print("Forecast result:")
print(result)
print("Content type:", content_type)
