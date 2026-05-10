def predict_future_savings(current_savings):

    months = [3, 6, 12]

    predictions = [
        current_savings * 3,
        current_savings * 6,
        current_savings * 12
    ]

    return months, predictions