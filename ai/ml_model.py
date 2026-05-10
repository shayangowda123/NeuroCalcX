from sklearn.tree import DecisionTreeClassifier
import numpy as np

X = np.array([
    [50000, 20000, 30000],
    [30000, 28000, 2000],
    [80000, 30000, 50000],
    [25000, 24000, 1000],
    [100000, 40000, 60000]
])

y = np.array([
    "LOW",
    "HIGH",
    "LOW",
    "HIGH",
    "LOW"
])

model = DecisionTreeClassifier()

model.fit(X, y)

def predict_risk(salary, expenses, savings):

    prediction = model.predict([
        [salary, expenses, savings]
    ])

    return prediction[0]