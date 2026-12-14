
100%
# Intelligent Agents – Book / Movie Recommendation System
database = {
    "movies": {
        "sci-fi": ["Interstellar", "Inception", "The Matrix", "Blade Runner 2049"],
        "comedy": ["Superbad", "The Grand Budapest Hotel", "Step Brothers"],
        "drama": ["The Shawshank Redemption", "Forrest Gump", "The Godfather"]
    },
    "books": {
        "sci-fi": ["Dune", "Neuromancer", "The Martian", "Foundation"],
        "comedy": ["The Hitchhiker's Guide to the Galaxy", "Good Omens"],
        "drama": ["To Kill a Mockingbird", "The Great Gatsby", "1984"]
    }
}

def recommendation_agent(media_type, genre):
    # Preprocessing inputs (Percepts)
    media_type = media_type.strip().lower()
    genre = genre.strip().lower()

    # Condition-Action Rule 1: Check media category
    if media_type in database:
        # Condition-Action Rule 2: Check genre
        if genre in database[media_type]:
            recommendations = database[media_type][genre]
            return f"\n[Agent Recommendation]: Based on your interest in {genre.title()} {media_type}, recommended titles are:\n-> " + ", ".join(recommendations)
        else:
            available_genres = ", ".join(database[media_type].keys())
            return f"\n[Agent Alert]: Genre '{genre}' not found for '{media_type}'. Available genres: {available_genres}."
    else:
        available_media = ", ".join(database.keys())
        return f"\n[Agent Alert]: Media type '{media_type}' not recognized. Available types: {available_media}."

# Main Execution
if __name__ == "__main__":
    print("========================================")
    print("   AI RECOMMENDATION AGENT ONLINE       ")
    print("========================================")

    user_media = input("Enter media type ('movies' or 'books'): ")
    user_genre = input("Enter preferred genre ('sci-fi', 'comedy', 'drama'): ")

    result = recommendation_agent(user_media, user_genre)
    print(result