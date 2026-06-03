import streamlit as st

st.title("Download Loan Report")

if "data" in st.session_state:

    df = st.session_state["data"]

    st.download_button(
        label="Download CSV Report",
        data=df.to_csv(index=False),
        file_name="loan_report.csv",
        mime="text/csv"
    )

else:
    st.warning("Upload data first")