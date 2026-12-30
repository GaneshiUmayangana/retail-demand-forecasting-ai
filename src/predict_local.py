
import joblib
import pandas as pd

model = joblib.load("models/retail_model.joblib")

sample = pd.DataFrame([{
    "lag_7_sales": 120,
    "lag_28_sales": 110,
    "discount_percentage": 10,
    "is_promotion": 1,
    "day_of_week": 5
}])

prediction = model.predict(sample)

print("Predicted next-week sales:", round(prediction[0], 2))
