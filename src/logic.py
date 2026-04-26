def evaluate_decision(data):
    risk = data.get("risk", 0)

    if risk >= 0.7:
        return "High Risk"
    elif risk >= 0.4:
        return "Medium Risk"
    else:
        return "Low Risk"