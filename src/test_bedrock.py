
from bedrock_explainer import explain_forecast


def run_test(test_name, test_function):
    try:
        test_function()
        print(f"PASSED: {test_name}")
    except ValueError as error:
        print(f"PASSED: {test_name} - Correctly rejected: {error}")
    except Exception as error:
        print(f"FAILED: {test_name} - {error}")


# Test 1: Historical sales cannot be zero
def test_zero_historical_sales():
    explain_forecast(
        historical_sales=0,
        predicted_sales=100,
        discount=10,
        promotion="Yes"
    )


# Test 2: Historical sales cannot be negative
def test_negative_historical_sales():
    explain_forecast(
        historical_sales=-10,
        predicted_sales=100,
        discount=10,
        promotion="Yes"
    )


# Test 3: Predicted sales cannot be negative
def test_negative_predicted_sales():
    explain_forecast(
        historical_sales=100,
        predicted_sales=-5,
        discount=10,
        promotion="Yes"
    )


# Test 4: Discount cannot exceed 100%
def test_invalid_discount():
    explain_forecast(
        historical_sales=100,
        predicted_sales=110,
        discount=150,
        promotion="Yes"
    )


# Test 5: Discount cannot be negative
def test_negative_discount():
    explain_forecast(
        historical_sales=100,
        predicted_sales=110,
        discount=-5,
        promotion="Yes"
    )


if __name__ == "__main__":

    print("\nBEDROCK INPUT VALIDATION TESTS\n")

    run_test("Zero historical sales", test_zero_historical_sales)

    run_test("Negative historical sales", test_negative_historical_sales)

    run_test("Negative predicted sales", test_negative_predicted_sales)

    run_test("Discount above 100%", test_invalid_discount)

    run_test("Negative discount", test_negative_discount)

    print("\nINPUT VALIDATION TESTING COMPLETED")
