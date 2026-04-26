from src.utils import check_consistency
from src.retrieval import retrieve_info
from src.logic import evaluate_decision


def safe_input(user_input):
    banned = ["illegal", "hack"]
    for word in banned:
        if word in user_input.lower():
            return False
    return True

def calculate_confidence(context, decision):
    score = 0.5  

    if "No relevant data" not in context:
        score += 0.3

    if decision in ["High Risk", "Medium Risk"]:
        score += 0.1

    return min(score, 1.0)

def run_agent(user_input):
    # Guardrail
    if not safe_input(user_input):
        return {"error": "Unsafe input detected"}

    retrieved_data = retrieve_info(user_input)
    context = " ".join(retrieved_data)

    if "No relevant data" in context:
        return {
            "input": user_input,
            "context": context,
            "decision": "Unknown",
            "warning": "No data available to make a decision"
        }

    risk_score = 0.5
    if "inflation" in context:
        risk_score += 0.2

    decision = evaluate_decision({"risk": risk_score})

    confidence = calculate_confidence(context, decision)

    result = {
        "input": user_input,
        "context": context,
        "decision": decision,
        "confidence": round(confidence, 2)
    }

    if not check_consistency(result):
        result["warning"] = "Low confidence in result"

    return result