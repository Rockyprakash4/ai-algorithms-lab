


# install required libraries
# pip install pandas scikit-learn


import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Movie dataset
data = {
    "title": [
        "Avengers",
        "Iron Man",
        "Spider Man",
        "Batman",
        "Superman",
        "Interstellar",
        "Inception",
        "Titanic",
        "The Notebook",
        "Doctor Strange"
    ],

    "genre": [
        "action superhero adventure",
        "action superhero technology",
        "action superhero adventure",
        "action superhero crime",
        "action superhero adventure",
        "science fiction space adventure",
        "science fiction thriller dream",
        "romance drama love",
        "romance drama love",
        "action superhero magic"
    ]
}

# Convert dataset into DataFrame
df = pd.DataFrame(data)

# Convert movie genres into numerical features
vectorizer = TfidfVectorizer()

genre_matrix = vectorizer.fit_transform(df["genre"])

# Calculate similarity between movies
similarity = cosine_similarity(genre_matrix)

# Recommendation function
def recommend_movie(movie_name):

    if movie_name not in df["title"].values:
        print("Movie not found!")
        return

    # Get movie index
    movie_index = df[df["title"] == movie_name].index[0]

    # Get similarity scores
    scores = list(enumerate(similarity[movie_index]))

    # Sort by similarity
    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    print("\nRecommended Movies:")

    count = 0

    for index, score in scores:

        if index == movie_index:
            continue

        print(
            df.iloc[index]["title"],
            "- Similarity:",
            round(score * 100, 2),
            "%"
        )

        count += 1

        if count == 3:
            break


# Main program
print("===== MOVIE RECOMMENDATION SYSTEM =====")

print("\nAvailable Movies:")

for movie in df["title"]:
    print("-", movie)

movie = input("\nEnter your favourite movie: ")

recommend_movie(movie)
