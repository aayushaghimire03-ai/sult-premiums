import streamlit as st
import pandas as pd
import plotly.express as px

from pricing.calculations import(load_mortality_data, get_qx, calculate_premium)
from database import init_db, insert_policy, get_policies

init_db()
st.set_page_config(
    page_title = "SULT Pricing Dashboard",
    layout = "wide",
    initial_sidebar_state="auto"
)

if "premium" not in st.session_state:
    st.session_state.premium = None

if "calculated_inputs" not in st.session_state:
    st.session_state.calculated_inputs = None


st.title("Life Insurance Pricing Dashboard")

st.write("Life Insurance Premiums using SULT")

df = load_mortality_data()
# For mortality graph in dashboard
mortality_df = df[["x", "qx"]].copy()

st.sidebar.header("Policy Information")

age = st.sidebar.number_input(
    "Issue Age",
    min_value=0,
    max_value=int(df["x"].max()),
    value=30,
    step=1
)

insurance_type = st.sidebar.selectbox(
    "Type of Insurance",
    ["Term", "Endowment", "Whole Life"]
)

if insurance_type in ["Term", "Endowment"]:

    term = st.sidebar.number_input(
        "Policy Term (Years)",
        min_value=1,
        max_value=int(df["x"].max()) - age + 1,
        value=min(20, int(df["x"].max()) - age + 1),
        step=1
    )

else:
    term = None

insurance_type = insurance_type.lower()


sum_assured = st.sidebar.number_input(
    "Sum Assured ($)",
    min_value=1,
    value=100000,
    step=10000
)

interest_rate = st.sidebar.number_input(
    "Interest Rate (%)",
    min_value=0.0,
    max_value=100.0,
    value=5.0,
    step=0.5
) / 100

st.subheader("Mortality Rates by Age")
fig = px.line(
    mortality_df,
    x="x",
    y="qx",
    title="SULT Annual Mortality Rates",
    labels={
        "x": "Age",
        "qx": "Annual Probability of Death (qx)"
    }
)
fig.update_layout(
    xaxis_title="Age",
    yaxis_title="Mortality Rate (qx)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

if st.sidebar.button("Calculate Premium"):

    try:
        premium = calculate_premium(
            df=df,
            age=age,
            term=term,
            sum_assured=sum_assured,
            insurance_type=insurance_type,
            interest_rate=interest_rate
        )

        st.session_state.premium = premium

        st.session_state.calculated_inputs = {
            "age": age,
            "insurance_type": insurance_type,
            "term": term,
            "sum_assured": sum_assured,
            "interest_rate": interest_rate
        }

    except ValueError as e:
        st.session_state.premium = None
        st.session_state.calculated_inputs = None
        st.error(str(e))


if st.session_state.premium is not None:

    st.success("Calculated annual premium!")

    st.metric(
        label="Annual Net Premium",
        value=f"${st.session_state.premium:,.2f}"
    )

if st.session_state.premium is not None:
    st.subheader("Purchase Insurance")

    if st.button("Buy Policy"):

        if st.session_state.premium is None:

            st.warning("Please calculate your premium first.")

        elif st.session_state.calculated_inputs != {
            "age": age,
            "insurance_type": insurance_type,
            "term": term,
            "sum_assured": sum_assured,
            "interest_rate": interest_rate
        }:

            st.warning(
                "Your policy information has changed. "
                "Please calculate your premium again."
            )

        else:

            policy_id = insert_policy(
                issue_age=age,
                insurance_type=insurance_type,
                policy_term=term,
                sum_assured=sum_assured,
                interest_rate=interest_rate,
                annual_premium=st.session_state.premium
            )

            st.success(
                f"Purchase request recorded! Policy ID: {policy_id}"
            )