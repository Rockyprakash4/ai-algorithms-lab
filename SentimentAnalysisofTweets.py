# Sentiment Analysis of Tweets / Reviews

positive_words = [
    "good", "great", "excellent", "awesome",
    "amazing", "love", "happy", "best",
    "wonderful", "fantastic"
]

negative_words = [
    "bad", "worst", "poor", "hate",
    "terrible", "awful", "sad", "disappointed",
    "boring", "waste"
]

def analyze_sentiment(text):

    words = text.lower().split()

    score = 0

    for word in words:

        # Remove basic punctuation
        word = word.strip(".,!?")

        if word in positive_words:
            score += 1

        elif word in negative_words:
            score -= 1

    if score > 0:
        return "Positive"

    elif score < 0:
        return "Negative"

    else:
        return "Neutral"


# Sample tweets/reviews
reviews = [
    "This phone is excellent",
    "I love this product",
    "The service is very bad",
    "Worst experience ever",
    "The product is okay",
    "Amazing quality and great service",
    "This product is boring"
]


print("SENTIMENT ANALYSIS")
print("-" * 40)

for review in reviews:

    sentiment = analyze_sentiment(review)

    print("Review    :", review)
    print("Sentiment :", sentiment)
    print("-" * 40)