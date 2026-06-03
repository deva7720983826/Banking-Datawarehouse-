import streamlit as st
import plotly.express as px

st.title("Loan Growth Trend")

if "data" in st.session_state:

    df = st.session_state["data"]

    growth = df.groupby("Month")["Loan_Amount"].sum().reset_index()

    fig = px.line(growth,
                  x="Month",
                  y="Loan_Amount",
                  title="Monthly Loan Growth")

    st.plotly_chart(fig)

else:
    st.warning("Upload data first")