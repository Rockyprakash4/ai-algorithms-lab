
# NLP with Transformers – Sentiment Analysis of Reviews / Tweets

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

# Main Interactive Section
print("=== SENTIMENT ANALYSIS TOOL ===")
user_review = input("Enter your tweet / review: ")

sentiment = analyze_sentiment(user_review)

print("\n------------------------------")
print("Review    :", user_review)
print("Sentiment :", sentiment)
print("------------------------------")