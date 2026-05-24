import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Personal Expenses Analytics",
    page_icon=".",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #eef2ff, #f8fafc);
}

/* Header Styling */
h1, h2, h3 {
    color: #1e293b;
    font-family: 'Segoe UI';
    font-weight: 700;
}

/* KPI Cards */
.kpi-card {
    background: rgba(255,255,255,0.9);
    padding: 20px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 6px 12px rgba(0,0,0,0.08);
    border-bottom: 5px solid #4f46e5;
    transition: 0.3s;
}

.kpi-card:hover {
    transform: translateY(-5px);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(to bottom, #1e3a8a, #2563eb);
    color: white;
}

/* Sidebar Text */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .css-1d391kg {
    color: white !important;
    font-weight: 600;
}

/* Buttons */
.stButton>button {
    background-color: #4f46e5;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px;
    font-weight: bold;
}

.stButton>button:hover {
    background-color: #3730a3;
    color: white;
}

/* Download Button */
.stDownloadButton>button {
    background-color: #059669;
    color: white;
    border-radius: 10px;
    font-weight: bold;
}

/* Insights Box */
.insight-box {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0 4px 8px rgba(0,0,0,0.08);
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN SYSTEM ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():

    col1, col2, col3 = st.columns([1,1.5,1])

    with col2:

        st.markdown("""
        <h1 style='text-align:center;'> Secure Dashboard Login</h1>
        """, unsafe_allow_html=True)

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):

            if username == "admin" and password == "1234":
                st.session_state.logged_in = True
                st.rerun()

            else:
                st.error("Invalid Username or Password")

if not st.session_state.logged_in:
    login()
    st.stop()

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():

    df = pd.read_csv("monthly_spending_dataset_2020_2025.csv")

    df["Month"] = pd.to_datetime(df["Month"])

    df["Year"] = df["Month"].dt.year
    df["Month_Name"] = df["Month"].dt.strftime("%B")

    return df

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
    width=90
)

st.sidebar.title(" Dashboard Filters")

# Year Filter
selected_year = st.sidebar.multiselect(
    "Select Year",
    options=sorted(df["Year"].unique()),
    default=sorted(df["Year"].unique())
)

# Month Filter
selected_month = st.sidebar.multiselect(
    "Select Month",
    options=sorted(df["Month_Name"].unique()),
    default=sorted(df["Month_Name"].unique())
)

# ---------------- FILTER DATA ----------------
filtered_df = df[
    (df["Year"].isin(selected_year)) &
    (df["Month_Name"].isin(selected_month))
]

# ---------------- HEADER ----------------
st.markdown("""
<h1 style='text-align:center;'>
. Personal Expenses Analytics Dashboard
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<p style='text-align:center; color:gray; font-size:18px;'>
Track Income, Expenses, Savings & Financial Growth
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- KPI SECTION ----------------
total_income = filtered_df["Income (₹)"].sum()
total_expense = filtered_df["Total Expenditure (₹)"].sum()
total_savings = filtered_df["Savings (₹)"].sum()
net_balance = total_income - total_expense

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4> Total Income</h4>
        <h2>₹ {total_income:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4> Total Expenses</h4>
        <h2>₹ {total_expense:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4> Total Savings</h4>
        <h2>₹ {total_savings:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class='kpi-card'>
        <h4>Net Balance</h4>
        <h2>₹ {net_balance:,.0f}</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- CHARTS ----------------
c1, c2 = st.columns(2)

# ---------------- TREND CHART ----------------
with c1:

    monthly_trend = filtered_df.groupby("Month")[
        ["Income (₹)", "Total Expenditure (₹)", "Savings (₹)"]
    ].sum().reset_index()

    fig_trend = go.Figure()

    fig_trend.add_trace(go.Scatter(
        x=monthly_trend["Month"],
        y=monthly_trend["Income (₹)"],
        mode='lines+markers',
        name='Income',
        line=dict(color='#10b981', width=3)
    ))

    fig_trend.add_trace(go.Scatter(
        x=monthly_trend["Month"],
        y=monthly_trend["Total Expenditure (₹)"],
        mode='lines+markers',
        name='Expenses',
        line=dict(color='#ef4444', width=3)
    ))

    fig_trend.add_trace(go.Scatter(
        x=monthly_trend["Month"],
        y=monthly_trend["Savings (₹)"],
        mode='lines+markers',
        name='Savings',
        line=dict(color='#3b82f6', width=3)
    ))

    fig_trend.update_layout(
        title="Financial Trend Analysis",
        template="plotly_white",
        height=420
    )

    st.plotly_chart(fig_trend, use_container_width=True)

# ---------------- PIE CHART ----------------
with c2:

    expense_columns = [
        "Groceries (₹)",
        "Rent (₹)",
        "Transportation (₹)",
        "Gym (₹)",
        "Utilities (₹)",
        "Healthcare (₹)",
        "EMI/Loans (₹)",
        "Dining & Entertainment (₹)",
        "Shopping & Wants (₹)"
    ]

    expense_sum = filtered_df[expense_columns].sum()

    expense_df = pd.DataFrame({
        "Category": expense_sum.index,
        "Amount": expense_sum.values
    })

    fig_pie = px.pie(
        expense_df,
        values="Amount",
        names="Category",
        hole=0.5,
        color_discrete_sequence=px.colors.qualitative.Bold,
        title=" Expense Distribution"
    )

    fig_pie.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(fig_pie, use_container_width=True)

# ---------------- BAR & AREA CHART ----------------
c3, c4 = st.columns(2)

# ---------------- BAR CHART ----------------
with c3:

    fig_bar = px.bar(
        expense_df,
        x="Category",
        y="Amount",
        color="Category",
        text_auto=True,
        title=" Category-wise Expenses",
        color_discrete_sequence=px.colors.qualitative.Vivid
    )

    fig_bar.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(fig_bar, use_container_width=True)

# ---------------- SAVINGS CHART ----------------
with c4:

    savings_df = filtered_df.groupby("Month")[
        ["Savings (₹)", "Investments (₹)"]
    ].sum().reset_index()

    fig_save = px.area(
        savings_df,
        x="Month",
        y=["Savings (₹)", "Investments (₹)"],
        title=" Savings & Investments Trend",
        color_discrete_sequence=["#3b82f6", "#8b5cf6"]
    )

    fig_save.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(fig_save, use_container_width=True)

# ---------------- INSIGHTS ----------------
st.markdown("---")

st.subheader(" Financial Insights")

highest_expense = expense_df.sort_values(
    by="Amount",
    ascending=False
).iloc[0]["Category"]

avg_expense = filtered_df["Total Expenditure (₹)"].mean()

highest_income_month = filtered_df.loc[
    filtered_df["Income (₹)"].idxmax(),
    "Month"
]

st.markdown(f"""
<div class='insight-box'>
 Highest Expense Category: <b>{highest_expense}</b>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class='insight-box'>
 Average Monthly Expense: <b>₹ {avg_expense:,.0f}</b>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class='insight-box'>
Highest Income Month: <b>{highest_income_month.strftime('%B %Y')}</b>
</div>
""", unsafe_allow_html=True)

# ---------------- DOWNLOAD BUTTON ----------------
st.markdown("---")

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label=" Download Filtered Dataset",
    data=csv,
    file_name="personal_expenses.csv",
    mime="text/csv",
    use_container_width=True
)

# ---------------- FOOTER ----------------
st.markdown("""
<hr>
<center>
<h4> Developed using Streamlit, Pandas & Plotly</h4>
</center>
""", unsafe_allow_html=True)