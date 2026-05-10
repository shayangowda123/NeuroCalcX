import re

def attendance_calc(text):

    numbers = list(map(int, re.findall(r'\d+', text)))

    if len(numbers) >= 2:

        attended = numbers[0]
        total = numbers[1]

        percent = (attended / total) * 100

        return f"""
Attendance = {percent:.2f}%

Warning:
You need improvement to reach 75%.
"""

    return "Invalid attendance input"