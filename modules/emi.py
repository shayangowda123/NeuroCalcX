import re

def emi_calc(text):

    text = text.lower()

    nums = list(map(float, re.findall(r'\d+', text)))

    if len(nums) >= 3:

        principal = nums[0]

        if "lakh" in text:
            principal *= 100000

        annual_rate = nums[1]
        years = nums[2]

        monthly_rate = annual_rate / 12 / 100
        months = years * 12

        emi = (
            principal * monthly_rate *
            (1 + monthly_rate) ** months
        ) / (
            ((1 + monthly_rate) ** months) - 1
        )

        total_payment = emi * months

        return f"""
Loan Amount: ₹{principal:,.0f}

Interest Rate: {annual_rate}%

Loan Duration: {years} years

Monthly EMI: ₹{emi:,.2f}

Total Payment: ₹{total_payment:,.2f}

AI Insight:
This EMI is financially manageable if your monthly income exceeds 3x the EMI amount.
"""

    return """
Invalid EMI input.

Example:
Calculate EMI for 10 lakh at 8% for 5 years
"""