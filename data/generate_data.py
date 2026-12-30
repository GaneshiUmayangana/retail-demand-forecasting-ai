

import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 1500

# Generate synthetic retail data
data = pd.DataFrame({
    "product_id": np.random.choice(
        ["SKU001", "SKU002", "SKU003", "SKU004", "SKU005"],
        n
    ),
    "lag_7_sales": np.random.randint(50, 200, n),
    "lag_28_sales": np.random.randint(50, 200, n),
    "discount_percentage": np.random.choice(
        [0, 5, 10, 15, 20, 30, 50], n
    ),
    "is_promotion": np.random.choice([0, 1], n),
    "day_of_week": np.random.randint(1, 8, n)
})

# Generate target sales
data["sales_next_week"] = (
    0.45 * data["lag_7_sales"]
    + 0.35 * data["lag_28_sales"]
    + 0.8 * data["discount_percentage"]
    + 15 * data["is_promotion"]
    + 2 * data["day_of_week"]
    + np.random.normal(0, 10, n)
)

data["sales_next_week"] = data["sales_next_week"].clip(lower=0)

# Save dataset
os.makedirs("data", exist_ok=True)

data.to_csv(r"C:\Users\GaneshiUmayangana\PycharmProjects\PythonProject\data\retail_sales.csv", index=False)

print(data.head())
print("Dataset created successfully!")
