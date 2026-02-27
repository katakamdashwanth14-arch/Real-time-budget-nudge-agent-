import pandas as pd
import numpy as np
from llm_engine import generate_nudge

def analyze(warning_threshold, critical_threshold):

    df = pd.read_csv("transactions.csv")

    if df.empty:
        return "No transactions yet."

    total_spent = df["amount"].sum()
    income = df["income"].iloc[-1]
    ratio = total_spent / income if income > 0 else 0

    breakdown = df.groupby("category")["amount"].sum().to_dict()

    # Z-score anomaly detection
    amounts = df["amount"]
    mean = amounts.mean()
    std = amounts.std() if amounts.std() != 0 else 1

    anomalies = df[np.abs((amounts - mean) / std) > 2]
    anomaly_flag = not anomalies.empty

    if ratio > critical_threshold:
        state = "CRITICAL"
    elif ratio > warning_threshold:
        state = "WARNING"
    else:
        state = "HEALTHY"

    return generate_nudge(state, total_spent, income, breakdown, anomaly_flag)