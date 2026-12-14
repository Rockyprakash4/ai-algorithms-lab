# Knowledge Base: Movies and Books categorized by genre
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
    media_type = media_type.lower()
    genre = genre.lower()
    
    # 1. Check if the media type exists in the database
    if media_type in database:
        
        # 2. Nested check: Check if the genre exists inside that media type
        if genre in database[media_type]:
            recommendations = database[media_type][genre]
            return f"\nBased on your interest in {genre.title()} {media_type}, I recommend: {', '.join(recommendations)}."
        else:
            return f"\nSorry, I don't have the genre '{genre}' in '{media_type}'."
            
    else:
        return f"\nSorry, I don't have '{media_type}' in the database. Try 'movies' or 'books'."

# --- User Input Section ---
if __name__ == "__main__":
    print("🤖 AI Recommendation Agent Online!\n")
    
    user_media = input("Do you want 'movies' or 'books'?: ")
    user_genre = input("What genre do you prefer ('sci-fi', 'comedy', 'drama')?: ")
    
    result = recommendation_agent(user_media, user_genre)
    print(result)