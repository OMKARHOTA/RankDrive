
# RISK SCORING ENGINE

RISK_WEIGHTS = {
    "Exclusivity Gap": 50,   # highest impact
    "Pricing Gap": 40,       # strong impact
    "Freshness Gap": 25     # lower impact
}



# SCORE CALCULATION


def calculate_risk_score(gaps):
    score = 0

    # Base scoring
    for gap in gaps:
        score += RISK_WEIGHTS.get(gap, 0)


    # COMBO BOOSTS (SMART LOGIC)


    # Pricing + Freshness → moderate concern
    if "Pricing Gap" in gaps and "Freshness Gap" in gaps:
        score += 10

    # Exclusivity + Pricing → 🚨 critical issue
    if "Exclusivity Gap" in gaps and "Pricing Gap" in gaps:
        score += 20

    # Cap score to 100
    return min(score, 100)


# RISK CLASSIFICATION


def classify_risk(score):
    if score >= 80:
        return "High Risk"
    elif score >= 50:
        return "Moderate Risk"
    else:
        return "Low Risk"



# MAIN FUNCTION


def risk_analysis(merchant, gaps):
    score = calculate_risk_score(gaps)
    status = classify_risk(score)

    return {
        "merchant": merchant,
        "risk_score": score,
        "status": status,
        "gaps": gaps
    }