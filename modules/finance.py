import re

def budget_planner(text):

    text = text.lower()

    numbers = list(map(float, re.findall(r'\d+', text)))

    if len(numbers) < 2:
        return None

    salary = numbers[0]

    expenses = numbers[1:]

    total_expense = sum(expenses)

    savings = salary - total_expense

    expense_ratio = (total_expense / salary) * 100

    # -----------------------------
    # FINANCIAL HEALTH SCORE
    # -----------------------------

    score = 100 - int(expense_ratio)

    if score >= 80:
        risk = "LOW"
    elif score >= 60:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    # -----------------------------
    # RECOMMENDATIONS
    # -----------------------------

    recommendations = []

    if expense_ratio > 70:
        recommendations.append(
            "Reduce unnecessary monthly expenses."
        )

    if savings < 10000:
        recommendations.append(
            "Increase savings for better financial stability."
        )

    if not recommendations:
        recommendations.append(
            "Your financial condition looks healthy."
        )

    return {
        "salary": salary,
        "expenses": expenses,
        "total_expense": total_expense,
        "savings": savings,
        "expense_ratio": expense_ratio,
        "score": score,
        "risk": risk,
        "recommendations": recommendations
    }