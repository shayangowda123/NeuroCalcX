def calculate_financial_score(salary, expenses, savings):

    if salary <= 0:
        return 0, "HIGH"

    savings_ratio = savings / salary
    expense_ratio = expenses / salary

    score = 100

    if expense_ratio > 0.8:
        score -= 40
    elif expense_ratio > 0.6:
        score -= 25
    elif expense_ratio > 0.4:
        score -= 10

    if savings_ratio > 0.4:
        score += 10
    elif savings_ratio < 0.2:
        score -= 20

    score = max(0, min(score, 100))

    if score >= 75:
        risk = "LOW"
    elif score >= 50:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    return score, risk