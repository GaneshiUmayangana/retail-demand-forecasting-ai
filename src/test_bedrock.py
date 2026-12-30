
import pytest
from bedrock_explainer import explain_forecast


def test_zero_historical_sales():
    with pytest.raises(ValueError):
        explain_forecast(
            historical_sales=0,
            predicted_sales=100,
            discount=10,
            promotion="Yes"
        )


def test_negative_historical_sales():
    with pytest.raises(ValueError):
        explain_forecast(
            historical_sales=-10,
            predicted_sales=100,
            discount=10,
            promotion="Yes"
        )


def test_negative_predicted_sales():
    with pytest.raises(ValueError):
        explain_forecast(
            historical_sales=100,
            predicted_sales=-5,
            discount=10,
            promotion="Yes"
        )


def test_invalid_discount():
    with pytest.raises(ValueError):
        explain_forecast(
            historical_sales=100,
            predicted_sales=110,
            discount=150,
            promotion="Yes"
        )


def test_negative_discount():
    with pytest.raises(ValueError):
        explain_forecast(
            historical_sales=100,
            predicted_sales=110,
            discount=-5,
            promotion="Yes"
        )
