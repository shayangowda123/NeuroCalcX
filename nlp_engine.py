import re
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_financial_data(text):

    text = text.lower()

    salary = 0
    expenses = {}

    salary_match = re.search(r'salary\s*(\d+)', text)

    if salary_match:
        salary = int(salary_match.group(1))

    categories = [
        "rent",
        "food",
        "travel",
        "emi",
        "bike",
        "shopping",
        "investment",
        "insurance",
        "medical"
    ]

    for cat in categories:
        match = re.search(rf'{cat}\s*(\d+)', text)

        if match:
            expenses[cat] = int(match.group(1))

    total_expense = sum(expenses.values())
    savings = salary - total_expense

    return {
        "salary": salary,
        "expenses": expenses,
        "total_expense": total_expense,
        "savings": savings
    }