import streamlit as st
import pandas as pd

# -------- CUSTOMER DATA GLOBAL --------

customer_data = pd.DataFrame({
    "Customer":["Amit","Rahul","Sneha","Priya","Rohit"],
    "Loan":[200000,150000,300000,180000,250000]
})

st.set_page_config(page_title="Banking Data Warehouse", layout="wide")

# -------- PAGE STATE --------
if "page" not in st.session_state:
    st.session_state.page = "home"


# -------- CSS --------

st.markdown("""
<style>

[data-testid="stSidebar"]{
display:none;
}

/* ---- BANK BACKGROUND ---- */

.stApp{
background-image: linear-gradient(rgba(5,15,40,0.85), rgba(5,15,40,0.85)),
url("https://images.unsplash.com/photo-1553729459-efe14ef6055d");
background-size: cover;
background-position: center;
background-attachment: fixed;
background-repeat:no-repeat;
color:white;
}

/* ---- HEADER ---- */

.header-box{
background: rgba(10,25,60,0.85);
padding:35px;
border-radius:20px;
text-align:center;
font-size:42px;
font-weight:bold;
box-shadow:0px 10px 30px rgba(0,0,0,0.6);
margin-bottom:30px;
border:1px solid rgba(255,255,255,0.3);
}

/* ---- NAVIGATION ---- */

.nav-box{
background: rgba(20,40,80,0.8);
padding:30px;
border-radius:20px;
text-align:center;
font-size:28px;
margin-bottom:30px;
border:1px solid rgba(255,255,255,0.3);
}

/* ---- BUTTON STYLE ---- */

div.stButton > button{
width:100%;
height:60px;
border-radius:14px;
background:white;
color:black;
font-weight:bold;
font-size:16px;
border:none;
box-shadow:0px 6px 20px rgba(0,0,0,0.4);
transition:0.3s;
}

div.stButton > button:hover{
transform:scale(1.05);
background:#f0f0f0;
}

/* ---- CARD STYLE ---- */

.card{
background: rgba(10,25,60,0.8);
padding:25px;
border-radius:18px;
border:1px solid rgba(255,255,255,0.3);
box-shadow:0px 8px 20px rgba(0,0,0,0.5);
}
            /* KPI Metric text white */

[data-testid="stMetricValue"]{
color:white !important;
font-size:28px;
font-weight:bold;
}

[data-testid="stMetricLabel"]{
color:white !important;
font-size:18px;
}

[data-testid="stMetricDelta"]{
color:#00ff9d !important;
font-size:16px;
}


</style>
""", unsafe_allow_html=True)

# -------- HEADER --------

st.markdown("""
<div class="header-box">
🏦 Banking Data Warehouse System
<br>
<span style="font-size:18px;font-weight:normal;">
Secure Banking Data Analytics Platform
</span>
</div>
""", unsafe_allow_html=True)

# -------- NAVIGATION --------

st.markdown("""
<div class="nav-box">
🚀 Navigation Menu
</div>
""", unsafe_allow_html=True)

col1,col2,col3,col4 = st.columns(4)

if col1.button("🏠 Home"):
    st.session_state.page = "home"

if col2.button("📊 Dashboard"):
    st.session_state.page = "dashboard"

if col3.button("👥 Customers"):
    st.session_state.page = "customers"

if col4.button("⬆ Upload Data"):
    st.session_state.page = "upload"

# SECOND ROW

col5,col6,col7,col8 = st.columns(4)

if col5.button("📈 Loan Growth"):
    st.session_state.page = "loan"

if col6.button("🏆 Top Customers"):
    st.session_state.page = "top"

if col7.button("🏦 Branch Analysis"):
    st.session_state.page = "branch"

if col8.button("📥 Reports"):
    st.session_state.page = "report"
# -------- PAGE CONTENT --------

if st.session_state.page == "home":

    colA,colB = st.columns(2)

    with colA:

        st.markdown("""
        <div class="card">
        <h3>🏦 Bank Information</h3>

        Bank Name : Bank of India<br><br>
        Head Office : Mumbai<br><br>
        System : Banking Data Warehouse Analytics

        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
        <h3>✅ Key Benefits of the System</h3>

        📊 Gain valuable insights into loan performance<br><br>

        📈 Track customer and loan growth trends<br><br>

        📄 Generate detailed loan reports in seconds

        </div>
        """, unsafe_allow_html=True)

    with colB:
        st.markdown("""
        <div class="card">
        <h3>📥 Sample Bank Loan Dataset (CSV)</h3>

        Download a sample CSV file to explore
        </div>
        """, unsafe_allow_html=True)

        sample = pd.DataFrame({
        "Customer":["Amit","Rahul","Sneha"],
        "Loan":[200000,150000,300000]
        })

        st.download_button(
        "⬇ Download Sample Dataset",
        sample.to_csv(index=False),
        "bank_loan_sample.csv"
        )

# -------- UPLOAD PAGE --------

elif st.session_state.page == "upload":

    st.header("⬆ Upload Banking Dataset")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if file is not None:

        df = pd.read_csv(file)

        # -------- SAVE DATA --------
        st.session_state["data"] = df

        st.success("✅ Dataset Uploaded Successfully")

        # -------- FULL DATA --------
        st.subheader("📊 Uploaded Dataset")

        st.dataframe(df)

        # -------- CUSTOMER DATA --------
        if "Customer_Name" in df.columns:

            st.subheader("👥 Customer List")

            st.dataframe(df[["Customer_ID","Customer_Name"]])

        # -------- BASIC ANALYSIS --------
        if "Loan_Amount" in df.columns:

            total_customers = df.shape[0]
            total_loan = df["Loan_Amount"].sum()

            col1,col2 = st.columns(2)

            col1.metric("Total Customers", total_customers)
            col2.metric("Total Loan Amount", f"₹ {total_loan}")
# -------- DASHBOARD --------

elif st.session_state.page == "dashboard":

    st.header("📊 Banking Analytics Dashboard")

    # Sample Data
    data = pd.DataFrame({
        "Month":["Jan","Feb","Mar","Apr","May","Jun"],
        "Loan":[200000,150000,300000,250000,270000,320000]
    })

    customer_data = pd.DataFrame({
        "Customer":["Amit","Rahul","Sneha","Priya","Rohit"],
        "Loan":[200000,150000,300000,180000,250000]
    })

    # ---- KPI CARDS ----

    col1,col2,col3 = st.columns(3)

    col1.metric("Total Customers", "1200", "+12%")

    col2.metric("Total Loan Amount", "₹25,00,000", "+8%")

    col3.metric("Active Loans", "350", "+5%")

    st.divider()

    # ---- CHARTS ----

    colA,colB = st.columns(2)

    with colA:

        st.subheader("📈 Monthly Loan Growth")

        st.line_chart(data.set_index("Month"))

    with colB:

        st.subheader("📊 Loan Distribution")

        st.bar_chart(data.set_index("Month"))

    st.divider()

    # ---- TOP CUSTOMERS ----

    st.subheader("🏆 Top Customers")

    st.bar_chart(customer_data.set_index("Customer"))

    st.divider()

    # -------- BRANCH ANALYSIS --------

elif st.session_state.page == "branch":

    st.header("🏦 Branch Analysis")

    if "data" in st.session_state:

        df = st.session_state["data"]

        if "Branch" in df.columns and "Loan" in df.columns:

            branch_data = df.groupby("Branch")["Loan"].sum().reset_index()

            st.subheader("📊 Branch Wise Loan Distribution")

            st.bar_chart(branch_data.set_index("Branch"))

            st.subheader("📋 Branch Loan Table")

            st.dataframe(branch_data)

        else:
            st.warning("Dataset must contain Branch and Loan columns")

    else:
        st.warning("⚠ Please upload dataset first")

    # ---- CUSTOMER TABLE ----

    st.subheader("👥 Customer Loan Data")

    st.dataframe(customer_data)

# -------- CUSTOMERS --------

elif st.session_state.page == "customers":

    st.header("👥 Customer Data")

    if "data" in st.session_state:

        df = st.session_state["data"]

        st.subheader("Customer List")

        st.dataframe(df[["Customer_ID","Customer_Name","Loan_Amount","Branch","City"]])

    else:

        st.warning("⚠ Please upload dataset first")

# -------- LOAN GROWTH --------

elif st.session_state.page == "loan":

    st.header("📈 Loan Growth")

    data = pd.DataFrame({
        "Year":[2021,2022,2023,2024],
        "Loan":[500000,650000,720000,900000]
    })

    st.line_chart(data.set_index("Year"))

# -------- TOP CUSTOMERS --------

elif st.session_state.page == "top":

    st.header("🏆 Top Customers")

    data = pd.DataFrame({
        "Customer":["Sneha","Amit","Rahul"],
        "Loan":[300000,200000,150000]
    })

    st.dataframe(data)

# -------- REPORT --------

elif st.session_state.page == "report":

    st.header("📥 Download Reports")

    report_data = pd.DataFrame({
        "Customer":["Amit","Rahul","Sneha"],
        "Loan":[200000,150000,300000]
    })

    st.download_button(
        "Download Loan Report",
        report_data.to_csv(index=False),
        "loan_report.csv"
    )