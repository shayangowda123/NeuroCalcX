def financial_forecast(savings):

    future_3_months = savings * 3

    future_6_months = savings * 6

    future_12_months = savings * 12

    insights = []

    if savings < 5000:

        risk = "HIGH"

        insights.append(
            "Savings are critically low."
        )

    elif savings < 20000:

        risk = "MEDIUM"

        insights.append(
            "Savings growth is moderate."
        )

    else:

        risk = "LOW"

        insights.append(
            "Strong savings potential detected."
        )

    return {
        "3_months": future_3_months,
        "6_months": future_6_months,
        "12_months": future_12_months,
        "risk": risk,
        "insights": insights
    }