import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
import numpy as np

data = {
    "salary": [50000, 70000, 100000, 120000, 80000],
    "expense": [30000, 40000, 50000, 70000, 45000],
    "savings": [20000, 30000, 50000, 50000, 35000],
    "risk_score": [80, 60, 40, 75, 50]
}

df = pd.DataFrame(data)

X = df[["salary", "expense"]]

y_savings = df["savings"]
y_risk = df["risk_score"]

savings_model = LinearRegression()
savings_model.fit(X, y_savings)

risk_model = RandomForestRegressor()
risk_model.fit(X, y_risk)

def predict_future(salary, expense):

    input_data = np.array([[salary, expense]])

    future_savings = savings_model.predict(input_data)[0]

    risk_score = risk_model.predict(input_data)[0]

    return {
        "future_savings": round(future_savings, 2),
        "risk_score": round(risk_score, 2)
    }