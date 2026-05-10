def emi_simulator(current_emi, extra_payment):

    reduced_interest = extra_payment * 12 * 0.18

    yearly_savings = extra_payment * 12

    return {
        "reduced_interest": reduced_interest,
        "yearly_savings": yearly_savings
    }

# ----------------------------------------
# RISK TIMELINE ENGINE
# ----------------------------------------

def financial_risk_timeline(savings):

    timeline = []

    current = savings

    for month in range(1, 13):

        current = current * 0.95

        timeline.append({
            "Month": month,
            "Projected Savings": int(current)
        })

    return timeline