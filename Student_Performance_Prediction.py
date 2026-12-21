
# Student Performance Prediction using Machine Learning

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Create dataset
data = {
    "study_hours": [
        1, 2, 3, 4, 5,
        6, 7, 8, 9, 10,
        2, 4, 6, 8, 10
    ],

    "marks": [
        20, 25, 35, 40, 50,
        60, 65, 75, 85, 95,
        30, 45, 62, 80, 98
    ]
}

# Convert into DataFrame
df = pd.DataFrame(data)

# Input and output
X = df[["study_hours"]]
y = df["marks"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict test results
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("===== STUDENT PERFORMANCE PREDICTION =====")

print("Model MAE:", round(mae, 2))
print("R2 Score:", round(r2, 2))

# Get user input
hours = float(input("\nEnter study hours: "))

# Predict marks
new_data = pd.DataFrame({
    "study_hours": [hours]
})

predicted_marks = model.predict(new_data)

print("Predicted Marks:", round(predicted_marks[0], 2))



# install in terminal : pip install pandas scikit-learn matplotlib