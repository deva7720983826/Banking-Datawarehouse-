import streamlit as st

st.title("Top Customers by Loan Amount")

if "data" in st.session_state:

    df = st.session_state["data"]

    top = df.sort_values("Loan_Amount", ascending=False).head(5)

    st.dataframe(top)

else:
    st.warning("Upload data first")