import streamlit as st
import pandas as pd

st.title("📊 Banking Dashboard")

if "data" in st.session_state:

    df = st.session_state["data"]

    total_customers = df["Customer_ID"].nunique()
    total_loan = df["Loan_Amount"].sum()
    remaining_balance = df["Remaining_Balance"].sum()
    avg_interest = df["Interest_Rate"].mean()

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Total Customers", total_customers)
    col2.metric("Total Loan Amount", total_loan)
    col3.metric("Remaining Balance", remaining_balance)
    col4.metric("Average Interest", round(avg_interest,2))

else:
    st.warning("Upload dataset first")