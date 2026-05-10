import re

def gst_calc(text):

    nums = list(map(float, re.findall(r'\d+', text)))

    if nums:

        amount = nums[0]

        gst = amount * 0.18

        total = amount + gst

        return f"""
Original Amount = ₹{amount}
GST (18%) = ₹{gst}
Final Amount = ₹{total}
"""

    return "Invalid GST input"