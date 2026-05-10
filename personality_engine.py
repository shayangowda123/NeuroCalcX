def detect_personality(salary, savings):

    ratio = savings / salary

    if ratio > 0.5:
        return "Aggressive Saver"

    elif ratio > 0.3:
        return "Balanced Planner"

    elif ratio > 0.1:
        return "Lifestyle Spender"

    else:
        return "Financially Risky"