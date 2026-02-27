def generate_nudge(state, spent, income, breakdown, anomaly_flag):

    if state == "CRITICAL":
        return "🚨 Bro your wallet needs CPR. Maybe chill on the Swiggy streak."

    elif state == "WARNING":
        return "⚠ You're dangerously close to overspending. Your bank account is sweating."

    else:
        return "✅ Solid control. Your future self is proud of you."
