def check_consistency(result):
    context = result.get("context", "")
    decision = result.get("decision", "")

    if "High Risk" in decision and "No relevant data" in context:
        return False
    return True