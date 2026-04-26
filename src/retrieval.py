knowledge_base = {
    "inflation": "Inflation reduces purchasing power and increases prices.",
    "interest rates": "Higher interest rates discourage borrowing and slow economic growth.",
    "investment": "Diversification reduces risk in investment portfolios."
}

def retrieve_info(query):
    results = []
    
    for key in knowledge_base:
        if key in query.lower():
            results.append(knowledge_base[key])
    
    if not results:
        return ["No relevant data found."]
    
    return results