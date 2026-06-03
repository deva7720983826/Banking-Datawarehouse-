import streamlit as st

st.title("Customer Loan Data")

if "data" in st.session_state:

    df = st.session_state["data"]

    search = st.text_input("Search Customer Name")

    if search:
        result = df[df["Customer_Name"].str.contains(search)]
        st.dataframe(result)

    else:
        st.dataframe(df)

else:
    st.warning("Upload data first")