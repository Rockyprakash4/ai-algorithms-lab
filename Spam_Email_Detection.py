
# Spam Email Detection using Machine Learning

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Training dataset
data = {
    "message": [
        "Congratulations you won a free prize",
        "Claim your free money now",
        "Win a free iPhone today",
        "You have won a lottery",
        "Get free offers now",
        "Hello how are you",
        "Can we meet tomorrow",
        "Please send me the project report",
        "Your meeting is scheduled today",
        "Let's have lunch together",
        "Please call me when you are free",
        "Your assignment submission is tomorrow"
    ],

    "label": [
        "spam", "spam", "spam", "spam", "spam",
        "ham", "ham", "ham", "ham", "ham",
        "ham", "ham"
    ]
}

# Convert data into DataFrame
df = pd.DataFrame(data)

# Separate input and output
X = df["message"]
y = df["label"]

# Convert text into numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(X)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Train Machine Learning model
model = MultinomialNB()
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

print("===== SPAM EMAIL DETECTION =====")
print("Model Accuracy:", round(accuracy * 100, 2), "%")

# Predict a new message
message = input("\nEnter a message: ")

message_data = vectorizer.transform([message])

result = model.predict(message_data)

if result[0] == "spam":
    print("Result: SPAM MESSAGE")
else:
    print("Result: NOT SPAM")


# install in terminal : pip install pandas scikit-learn