import streamlit as st
from prediction_helper import predict

# Page configuration
st.set_page_config(
    page_title="ABC Finance: Credit Risk Modelling",
    page_icon="📊",
    layout="wide"
)

# App title
st.title("📊 ABC Finance: Credit Risk Modelling")
st.markdown(
    "Estimate a customer's **default probability**, **credit score**, and **risk rating** based on financial and credit behavior."
)

st.divider()

# Section 1: Applicant details
st.subheader("👤 Applicant & Loan Details")

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        step=1,
        value=28
    )

with col2:
    income = st.number_input(
        "Annual Income",
        min_value=0,
        value=1200000
    )

with col3:
    loan_amount = st.number_input(
        "Loan Amount",
        min_value=0,
        value=2560000
    )

# Loan to income ratio
loan_to_income_ratio = loan_amount / income if income > 0 else 0

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        label="Loan to Income Ratio",
        value=f"{loan_to_income_ratio:.2f}"
    )

with col5:
    loan_tenure_months = st.number_input(
        "Loan Tenure (months)",
        min_value=0,
        step=1,
        value=36
    )

with col6:
    avg_dpd_per_delinquency = st.number_input(
        "Average DPD",
        min_value=0,
        value=20
    )

st.divider()

# Section 2: Credit behavior
st.subheader("💳 Credit Behaviour")

col7, col8, col9 = st.columns(3)

with col7:
    delinquency_ratio = st.number_input(
        "Delinquency Ratio (%)",
        min_value=0,
        max_value=100,
        step=1,
        value=30
    )

with col8:
    credit_utilization_ratio = st.number_input(
        "Credit Utilization Ratio (%)",
        min_value=0,
        max_value=100,
        step=1,
        value=30
    )

with col9:
    num_open_accounts = st.number_input(
        "Open Loan Accounts",
        min_value=1,
        max_value=4,
        step=1,
        value=2
    )

st.divider()

# Section 3: Loan profile
st.subheader("🏠 Loan Profile")

col10, col11, col12 = st.columns(3)

with col10:
    residence_type = st.selectbox(
        "Residence Type",
        ["Owned", "Rented", "Mortgage"]
    )

with col11:
    loan_purpose = st.selectbox(
        "Loan Purpose",
        ["Education", "Home", "Auto", "Personal"]
    )

with col12:
    loan_type = st.selectbox(
        "Loan Type",
        ["Unsecured", "Secured"]
    )

st.divider()

# Prediction button
if st.button("Calculate Risk", type="primary", use_container_width=True):
    probability, credit_score, rating = predict(
        age,
        income,
        loan_amount,
        loan_tenure_months,
        avg_dpd_per_delinquency,
        delinquency_ratio,
        credit_utilization_ratio,
        num_open_accounts,
        residence_type,
        loan_purpose,
        loan_type
    )

    st.success("Credit risk calculation completed successfully.")

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        st.metric(
            label="Default Probability",
            value=f"{probability:.2%}"
        )

    with result_col2:
        st.metric(
            label="Credit Score",
            value=credit_score
        )

    with result_col3:
        st.metric(
            label="Rating",
            value=rating
        )