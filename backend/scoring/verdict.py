def get_verdict(score: float) -> str:
    if score >= 70:
        return "High Fit"
    elif score >= 40:
        return "Medium Fit"
    else:
        return "Low Fit"
