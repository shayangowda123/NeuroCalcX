def financial_twin_simulation(salary, expenses):

    scenarios = {}

    total_expense = sum(expenses.values())

    # Job loss scenario
    survival_months = round((salary * 3) / total_expense, 1)

    scenarios["job_loss"] = {
        "survival_months": survival_months
    }

    # Inflation scenario
    inflated_expense = total_expense * 1.15

    scenarios["inflation"] = {
        "new_expense": inflated_expense,
        "remaining_savings": salary - inflated_expense
    }

    return scenarios