
import streamlit as st
import pandas as pd
import json

from retail_ai_assistant import generate_retail_forecast


# Page configuration
st.set_page_config(
    page_title="Retail Demand Forecasting AI",
    page_icon="📊",
    layout="wide"
)


# Application heading
st.title("📊 Retail Demand Forecasting AI Assistant")

st.write(
    "Predict retail product demand using Machine Learning "
    "and generate business explanations using Amazon Bedrock."
)

st.divider()


# Sidebar inputs
st.sidebar.header("Forecast Input Parameters")

lag_7_sales = st.sidebar.number_input(
    "Sales during previous 7-day period",
    min_value=0.0,
    value=120.0
)

lag_28_sales = st.sidebar.number_input(
    "Sales during previous 28-day period",
    min_value=0.0,
    value=115.0
)

discount_percentage = st.sidebar.slider(
    "Discount Percentage",
    min_value=0,
    max_value=100,
    value=10
)

promotion = st.sidebar.selectbox(
    "Promotion Status",
    ["Yes", "No"]
)

day_of_week = st.sidebar.selectbox(
    "Day of Week",
    options=list(range(7)),
    format_func=lambda x: [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ][x]
)


# Generate forecast
if st.button("Generate Demand Forecast", type="primary"):

    try:
        with st.spinner("Generating forecast and AI explanation..."):

            result = generate_retail_forecast(
                lag_7_sales=lag_7_sales,
                lag_28_sales=lag_28_sales,
                discount_percentage=discount_percentage,
                is_promotion=1 if promotion == "Yes" else 0,
                day_of_week=day_of_week
            )

        # Store result so it remains visible after reruns
        st.session_state["forecast_result"] = result

        st.success("Forecast generated successfully!")

    except Exception as error:
        st.error(f"Forecast generation failed: {error}")


# Display results when available
if "forecast_result" in st.session_state:

    result = st.session_state["forecast_result"]

    explanation = result["ai_explanation"]

    st.divider()

    # KPI section
    st.subheader("Forecast Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Historical Sales",
            f"{result['historical_sales']:.2f} units"
        )

    with col2:
        st.metric(
            "Predicted Sales",
            f"{result['predicted_sales']:.2f} units"
        )

    with col3:
        percentage = explanation["percentage_change"]

        st.metric(
            "Sales Change",
            f"{percentage:.2f}%",
            delta=f"{percentage:.2f}%"
        )

    st.divider()

    # Forecast comparison chart
    st.subheader("Historical vs Predicted Sales")

    chart_data = pd.DataFrame({
        "Sales Type": [
            "Historical Sales",
            "Predicted Sales"
        ],
        "Units": [
            result["historical_sales"],
            result["predicted_sales"]
        ]
    })

    st.bar_chart(
        chart_data.set_index("Sales Type")
    )

    st.divider()

    # Input summary
    st.subheader("Forecast Input Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Discount",
        f"{result['discount_percentage']}%"
    )

    col2.metric(
        "Promotion",
        result["promotion"]
    )

    col3.metric(
        "Day of Week",
        [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ][day_of_week]
    )

    st.divider()

    # AI explanation
    st.subheader("AI-Generated Business Explanation")

    st.write("**Forecast Summary**")
    st.write(explanation["forecast_summary"])

    st.write("**Promotion Information**")
    st.write(explanation["promotion_impact"])

    st.write("**Inventory Recommendation**")
    st.info(explanation["inventory_recommendation"])

    st.write("**Risk Level**")

    risk = explanation["risk_level"]

    if risk == "Low":
        st.success(risk)
    elif risk == "Medium":
        st.warning(risk)
    else:
        st.error(risk)

    st.divider()

    # Download report
    st.subheader("Download Forecast Report")

    report = json.dumps(result, indent=4)

    st.download_button(
        label="Download Forecast Report (JSON)",
        data=report,
        file_name="retail_forecast_report.json",
        mime="application/json"
    )


# Footer
st.divider()

st.caption(
    "Retail Demand Forecasting AI Assistant | "
    "Random Forest Machine Learning + Amazon Bedrock Nova Lite"
)
