def detect_personality(savings_ratio):

    if savings_ratio > 0.5:
        return "Aggressive Saver"

    elif savings_ratio > 0.3:
        return "Balanced Planner"

    elif savings_ratio > 0.1:
        return "Lifestyle Spender"

    else:
        return "Debt Risk User"


def generate_recommendations(score, risk, savings):

    recommendations = []

    if risk == "HIGH":
        recommendations.append(
            "Reduce unnecessary monthly expenses."
        )

    if savings < 5000:
        recommendations.append(
            "Increase emergency savings fund."
        )

    if score > 75:
        recommendations.append(
            "You are financially stable. Consider investments."
        )

    recommendations.append(
        "Track expenses consistently for better forecasting."
    )

    return recommendations