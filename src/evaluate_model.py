import json

MAE_THRESHOLD = 20
RMSE_THRESHOLD = 25

def evaluate_model(metrics):
    mae = metrics["mae"]
    rmse = metrics["rmse"]

    if mae <= MAE_THRESHOLD and rmse <= RMSE_THRESHOLD:
        print("MODEL APPROVED FOR DEPLOYMENT")
        return True
    else:
        print("MODEL REJECTED")
        return False


if __name__ == "__main__":
    with open("models/metrics.json", "r") as file:
        metrics = json.load(file)

    result = evaluate_model(metrics)

    if not result:
        raise SystemExit("Model failed evaluation gate.")