#Bayesian Network – Student Pass / Fail Prediction under Uncertainty
from sklearn.naive_bayes import GaussianNB

# Expanded dataset with realistic borderline overlap
X = [
    [85, 75, 4], [90, 80, 5], [78, 65, 3], [88, 70, 4], [72, 60, 2], [65, 58, 3],  # PASS
    [40, 30, 1], [50, 42, 1], [35, 25, 0], [55, 38, 2], [68, 48, 1], [60, 52, 2]   # FAIL
]
y = ['PASS', 'PASS', 'PASS', 'PASS', 'PASS', 'PASS',
     'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL']

model = GaussianNB()
model.fit(X, y)

print("=== STUDENT PASS PREDICTION (UNCERTAINTY MODEL) ===")
att = float(input("Enter Attendance (%): "))
mark = float(input("Enter Internal Mark (out of 100): "))
hours = float(input("Enter Study Hours per Day: "))

pred = model.predict([[att, mark, hours]])[0]
prob = model.predict_proba([[att, mark, hours]])[0]
pass_percentage = round(prob[list(model.classes_).index('PASS')] * 100, 2)

print("\n-----------------------------")
print("Prediction      :", pred)
print("Pass Probability:", pass_percentage, "%")
print("-----------------------------")