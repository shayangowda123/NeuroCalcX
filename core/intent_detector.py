def detect_intent(text):

    text = text.lower()

    if "attendance" in text:
        return "attendance"

    elif "gst" in text:
        return "gst"

    elif "emi" in text or "loan" in text:
        return "emi"

    elif "%" in text or "percentage" in text:
        return "percentage"

    elif "salary" in text:
        return "budget"

    elif "previous result" in text:
        return "memory"

    else:
        return "general"