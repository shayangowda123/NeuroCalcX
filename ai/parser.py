import re

def extract_financial_data(query):

    query = query.lower()

    pairs = re.findall(r'([a-zA-Z]+)\s*(\d+)', query)

    data = {}

    for key, value in pairs:
        data[key] = int(value)

    salary = data.get("salary", 0)

    expenses = {
        k: v for k, v in data.items()
        if k != "salary"
    }

    total_expenses = sum(expenses.values())

    savings = salary - total_expenses

    return {
        "salary": salary,
        "expenses": expenses,
        "total_expenses": total_expenses,
        "savings": savings
    }