from sklearn.ensemble import IsolationForest
import numpy as np

def detect_fraud(text):

    suspicious_words = [
        "scam",
        "fraud",
        "illegal",
        "audit",
        "corruption",
        "fake",
        "crore"
    ]

    text = text.lower()

    score = 0

    for word in suspicious_words:

        if word in text:
            score += 1

    # -----------------------------
    # ML MODEL
    # -----------------------------

    X = np.array([
        [1],
        [2],
        [1],
        [2],
        [10]
    ])

    model = IsolationForest(
        contamination=0.2,
        random_state=42
    )

    model.fit(X)

    prediction = model.predict([[score]])

    if prediction[0] == -1:

        return f"""
⚠ AI Fraud Detection Alert

Anomalous financial behavior detected.

Risk Score: {score}

Threat Level: HIGH
"""

    return None