
#install required libraries
#pip install pandas scikit-learn

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Create dataset
data = {
    "review": [
        "This product is excellent",
        "I really love this product",
        "Amazing quality and great service",
        "Very happy with my purchase",
        "This is a wonderful product",
        "The product is very bad",
        "I hate this product",
        "Terrible quality and poor service",
        "Very disappointed with this purchase",
        "Worst product I have ever bought",
        "The product is okay",
        "It is an average product",
        "Nothing special about this product",
        "The quality is normal",
        "It is neither good nor bad"
    ],

    "sentiment": [
        "Positive", "Positive", "Positive",
        "Positive", "Positive",
        "Negative", "Negative", "Negative",
        "Negative", "Negative",
        "Neutral", "Neutral", "Neutral",
        "Neutral", "Neutral"
    ]
}

# Convert dataset into DataFrame
df = pd.DataFrame(data)

# Separate input and output
X = df["review"]
y = df["sentiment"]

# Convert text into numerical features
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create Machine Learning model
model = LogisticRegression(max_iter=1000)

# Train model
model.fit(X_train, y_train)

# Predict test data
predictions = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("===== SENTIMENT ANALYSIS =====")

print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# Predict user review
review = input("\nEnter your product review: ")

review_vector = vectorizer.transform([review])

result = model.predict(review_vector)

print("\nPredicted Sentiment:", result[0])
