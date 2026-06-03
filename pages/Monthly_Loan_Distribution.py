import streamlit as st
import plotly.express as px

st.title("Monthly Loan Distribution")

if "data" in st.session_state:

    df = st.session_state["data"]

    monthly = df.groupby("Month")["Loan_Amount"].sum().reset_index()

    fig = px.bar(monthly,
                 x="Month",
                 y="Loan_Amount",
                 title="Monthly Loan Distribution")

    st.plotly_chart(fig)

else:
    st.warning("Upload data first.")