def generate_ai_insight(merchant, gaps, score):
    """
    Generate business-readable insight (AI-style reasoning)
    """

    if not gaps:
        return f"{merchant} is performing well with no significant competitive gaps."

    gap_text = ", ".join(gaps)

    # Special case: only freshness gap
    if "Freshness Gap" in gaps and len(gaps) == 1:
        return (
            f"{merchant} shows delayed deal updates compared to competitors. "
            f"This may result in outdated offers being displayed, reducing user trust and conversions."
        )

    # High risk
    if score >= 70:
        return (
            f"{merchant} is at high risk due to {gap_text}. "
            f"This indicates strong competitive pressure and potential partner dissatisfaction. "
            f"Immediate renegotiation or promotional alignment is recommended."
        )

    # Moderate risk
    return (
        f"{merchant} shows moderate risk due to {gap_text}. "
        f"These gaps may impact competitiveness and should be monitored closely."
    )