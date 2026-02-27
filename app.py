import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(page_title="Smart Budget Nudge Agent", layout="wide")

# ---------- FINTECH UI ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
.block-container {
    padding-top: 2rem;
}
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255,255,255,0.1);
}
.stButton>button {
    background: linear-gradient(90deg, #3b82f6, #6366f1);
    color: white;
    border-radius: 10px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN SESSION ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# ---------------- LOGIN PAGE ----------------
if not st.session_state.logged_in:

    st.markdown("## 🔐 Login to Budget Agent")

    username = st.text_input("Enter Your Name")

    if st.button("Login"):
        if username.strip() != "":
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"Welcome {username} 👋")
            st.rerun()
        else:
            st.error("Please enter your name")

    st.stop()

# ---------------- DASHBOARD ----------------
st.title(f"💰 Welcome, {st.session_state.username}!")

# Initialize session variables
if "transactions" not in st.session_state:
    st.session_state.transactions = pd.DataFrame(
        columns=["category", "amount", "timestamp"]
    )

if "monthly_budget" not in st.session_state:
    st.session_state.monthly_budget = 0.0

if "category_limits" not in st.session_state:
    st.session_state.category_limits = {}

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙ Budget Setup")

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

if st.session_state.monthly_budget == 0:
    st.session_state.monthly_budget = st.sidebar.number_input(
        "Set Monthly Budget", min_value=0.0
    )
else:
    st.sidebar.success(f"Monthly Budget: ₹{st.session_state.monthly_budget}")

st.sidebar.subheader("📂 Add Category Limit")

new_category = st.sidebar.text_input("Category Name")
category_limit = st.sidebar.number_input("Category Limit", min_value=0.0)

if st.sidebar.button("Add Category"):
    if new_category.strip():
        st.session_state.category_limits[new_category] = category_limit
        st.sidebar.success(f"{new_category} limit set")

st.sidebar.subheader("💸 Add Transaction")

if st.session_state.category_limits:
    category = st.sidebar.selectbox(
        "Select Category",
        list(st.session_state.category_limits.keys())
    )
else:
    category = None
    st.sidebar.info("Add category first")

amount = st.sidebar.number_input("Transaction Amount", min_value=0.0)

if st.sidebar.button("Add Transaction"):
    if category and amount > 0:
        new_row = {
            "category": category,
            "amount": amount,
            "timestamp": datetime.now()
        }
        st.session_state.transactions = pd.concat(
            [st.session_state.transactions, pd.DataFrame([new_row])],
            ignore_index=True
        )
        st.sidebar.success("Transaction Added")

if st.sidebar.button("🔄 Reset Month"):
    st.session_state.transactions = pd.DataFrame(
        columns=["category", "amount", "timestamp"]
    )
    st.sidebar.success("Month Reset")

# ---------------- MAIN DASHBOARD ----------------

df = st.session_state.transactions

if not df.empty and st.session_state.monthly_budget > 0:

    total_spent = df["amount"].sum()
    budget = st.session_state.monthly_budget
    ratio = total_spent / budget

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Spent", f"₹{round(total_spent,2)}")
    col2.metric("Monthly Budget", f"₹{budget}")
    col3.metric("Budget Used %", f"{round(ratio*100,2)}%")

    st.progress(min(ratio, 1.0))

    if ratio < 0.5:
        st.success("🟢 Financial Health: Stable")
    elif ratio < 0.8:
        st.warning("🟡 Financial Health: Moderate Risk")
    else:
        st.error("🔴 Financial Health: Critical Overspending")

    st.subheader("📊 Category Spending")

    breakdown = df.groupby("category")["amount"].sum()

    colors = []
    for cat in breakdown.index:
        limit = st.session_state.category_limits.get(cat, 0)
        spent = breakdown[cat]
        if limit > 0 and spent > limit:
            colors.append("#ef4444")
        else:
            colors.append("#22c55e")

    plt.figure(figsize=(8,4))
    plt.bar(breakdown.index, breakdown.values, color=colors)
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(plt)

    st.subheader("🚨 Category Alerts")

    for cat in st.session_state.category_limits:
        limit = st.session_state.category_limits[cat]
        spent = breakdown.get(cat, 0)
        remaining = limit - spent

        if spent > limit:
            st.error(f"{cat} exceeded by ₹{abs(remaining)}")
        else:
            st.info(f"{cat}: ₹{remaining} remaining")

    st.subheader("🧾 Transactions")
    st.dataframe(df)

else:
    st.info("Set monthly budget and add category limits to begin.")