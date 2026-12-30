
from src.evaluate_model import evaluate_model

# Artificially create a poor evaluation result
bad_metrics = {
    "mae": 100,
    "rmse": 150
}

result = evaluate_model(bad_metrics)

assert result is False

print("FAILED MODEL TEST PASSED")
print("The poor model was correctly rejected.")
