from textblob import TextBlob

def generate_ai_insights(user_input, result):

    text = user_input.lower()

    insights = []

    # ----------------------------------------
    # EMOTION DETECTION
    # ----------------------------------------

    emotion_keywords = [
        "stress",
        "worried",
        "debt",
        "loan pressure",
        "confused",
        "problem"
    ]

    detected_emotion = False

    for word in emotion_keywords:

        if word in text:

            insights.append(
                "AI detected possible financial stress."
            )

            insights.append(
                "Simplified financial planning is recommended."
            )

            detected_emotion = True

            break

    # ----------------------------------------
    # SENTIMENT ANALYSIS
    # ----------------------------------------

    sentiment = TextBlob(user_input).sentiment.polarity

    if sentiment < 0:

        insights.append(
            "Negative financial sentiment detected."
        )

    # ----------------------------------------
    # EMI INSIGHTS
    # ----------------------------------------

    if "emi" in text:

        insights.append(
            "Consider increasing EMI slightly to reduce long-term interest."
        )

    # ----------------------------------------
    # SAVINGS INSIGHTS
    # ----------------------------------------

    if "salary" in text:

        insights.append(
            "AI recommends maintaining at least 30% monthly savings."
        )

    if not insights:

        insights.append(
            "Financial behavior appears stable."
        )

    return insights