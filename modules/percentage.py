import re

def percentage_calc(text):

    nums = list(map(float, re.findall(r'\d+', text)))

    if len(nums) >= 2:

        value = nums[0]
        total = nums[1]

        result = (value / total) * 100

        return f"Percentage = {result:.2f}%"

    return "Invalid percentage input"