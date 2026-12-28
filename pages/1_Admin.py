# Password authentication
import streamlit as st

st.title("Administrative Dashboard")

if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False

if not st.session_state.admin_authenticated:

    password = st.text_input(
        "Admin Password",
        type="password"
    )

    if st.button("Login"):

        if password == st.secrets["admin"]["password"]:
            st.session_state.admin_authenticated = True
            st.rerun()

        else:
            st.error("Incorrect password")

    st.stop()


import pandas as pd
import plotly.express as px
import streamlit as st

import sys
from pathlib import Path

# Add the main project directory to Python's import path
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from database import get_policies

policies = get_policies()

df = pd.DataFrame(policies)

st.header("Business Overview")
if not df.empty:
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Policies",
                len(df))
    col2.metric(
        "Total Sum Assured",
        f"${df['sum_assured'].sum():,.2f}"
    )
    col3.metric(
        "Total Annual Premium",
        f"${df['annual_premium'].sum():,.2f}"
    )
    col4.metric(
        "Total Annual Premium",
        f"${df['annual_premium'].sum():,.2f}"
    )

else:
    st.info("No policy records available yet.")
st.divider()

st.header("Policy Records")
st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

#A plot for number of policies by insurance type
fig = px.bar(
    df.groupby("insurance_type").size().reset_index(
        name="number_of_policies"
    ),
    x="insurance_type",
    y="number_of_policies",
    title="Policies by Insurance Type"
)

st.plotly_chart(
    fig,
    use_container_width=True
)