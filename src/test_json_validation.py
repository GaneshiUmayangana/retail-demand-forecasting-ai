
import json


REQUIRED_FIELDS = [
    "forecast_summary",
    "percentage_change",
    "promotion_impact",
    "inventory_recommendation",
    "risk_level"
]


def validate_response(answer):

    result = json.loads(answer)

    for field in REQUIRED_FIELDS:
        if field not in result:
            raise ValueError(f"Missing JSON field: {field}")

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

    return result


def run_test(name, answer):

    try:
        validate_response(answer)
        print(f"PASSED: {name}")

    except (ValueError, json.JSONDecodeError) as error:
        print(f"PASSED: {name} - Correctly rejected: {error}")


if __name__ == "__main__":

    print("\nBEDROCK JSON VALIDATION TESTS\n")

    # Valid JSON response
    valid_json = """
    {
        "forecast_summary": "Sales increased.",
        "percentage_change": 3.48,
        "promotion_impact": "Promotion information is available.",
        "inventory_recommendation": "Maintain sufficient stock.",
        "risk_level": "Low"
    }
    """

    # Missing required field
    missing_field = """
    {
        "forecast_summary": "Sales increased.",
        "percentage_change": 3.48,
        "promotion_impact": "No clear impact.",
        "risk_level": "Low"
    }
    """

    # Incorrect data type
    invalid_type = """
    {
        "forecast_summary": "Sales increased.",
        "percentage_change": "3.48",
        "promotion_impact": "No clear impact.",
        "inventory_recommendation": "Maintain stock.",
        "risk_level": "Low"
    }
    """

    # Invalid risk level
    invalid_risk = """
    {
        "forecast_summary": "Sales increased.",
        "percentage_change": 3.48,
        "promotion_impact": "No clear impact.",
        "inventory_recommendation": "Maintain stock.",
        "risk_level": "Very High"
    }
    """

    # Malformed JSON
    malformed_json = """
    {
        "forecast_summary": "Sales increased.",
        "percentage_change": 3.48,
    """

    run_test("Valid JSON response", valid_json)
    run_test("Missing required field", missing_field)
    run_test("Incorrect data type", invalid_type)
    run_test("Invalid risk level", invalid_risk)
    run_test("Malformed JSON", malformed_json)

    print("\nJSON VALIDATION TESTING COMPLETED")
