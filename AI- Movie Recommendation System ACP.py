import random
from textblob import TextBlob

# ---------------------------
# Movie Database
# ---------------------------

Movies = [
    # -------------------------
    # 🔴 Netflix Popular Films
    # -------------------------

    {
        "title": "Red Notice",
        "genre": "Action",
        "imdb": 6.3,
        "overview": "An FBI profiler teams up with a notorious art thief to catch the world's most wanted criminal."
    },
    {
        "title": "Extraction",
        "genre": "Action",
        "imdb": 6.8,
        "overview": "A fearless mercenary embarks on a dangerous mission to rescue a kidnapped child from ruthless criminals."
    },
    {
        "title": "Bird Box",
        "genre": "Thriller",
        "imdb": 6.6,
        "overview": "A mysterious force drives people to deadly violence, forcing a mother to protect her children in darkness."
    },
    {
        "title": "The Gray Man",
        "genre": "Action",
        "imdb": 6.5,
        "overview": "A CIA operative uncovers agency secrets and becomes the target of a global manhunt."
    },
    {
        "title": "Don't Look Up",
        "genre": "Comedy",
        "imdb": 7.2,
        "overview": "Two scientists try to warn humanity about a comet that will destroy Earth, but no one takes them seriously."
    },
    {
        "title": "The Irishman",
        "genre": "Crime",
        "imdb": 7.8,
        "overview": "An aging hitman reflects on his involvement with organized crime and betrayal."
    },
    {
        "title": "Army of the Dead",
        "genre": "Horror",
        "imdb": 5.7,
        "overview": "A group of mercenaries attempt a dangerous casino heist in a zombie-infested Las Vegas."
    },
    {
        "title": "Enola Holmes",
        "genre": "Adventure",
        "imdb": 6.6,
        "overview": "The clever sister of Sherlock Holmes embarks on a daring quest to find her missing mother."
    },
    {
        "title": "The Adam Project",
        "genre": "Sci-Fi",
        "imdb": 6.7,
        "overview": "A time-traveling pilot teams up with his younger self to save the future."
    },
    {
        "title": "Glass Onion",
        "genre": "Mystery",
        "imdb": 7.1,
        "overview": "Detective Benoit Blanc investigates a billionaire and his friends during a luxurious island getaway."
    },
    {
        "title": "The Mother",
        "genre": "Action",
        "imdb": 5.6,
        "overview": "A deadly assassin comes out of hiding to protect the daughter she once gave up."
    },
    {
        "title": "Triple Frontier",
        "genre": "Action",
        "imdb": 6.4,
        "overview": "Former special forces operatives reunite for a risky heist in South America."
    },
    {
        "title": "Marriage Story",
        "genre": "Drama",
        "imdb": 7.9,
        "overview": "A couple navigates a painful divorce that tests their love and commitment."
    },
    {
        "title": "The Platform",
        "genre": "Thriller",
        "imdb": 7.0,
        "overview": "Prisoners in a vertical jail struggle to survive as food descends from above."
    },
    {
        "title": "To All the Boys I've Loved Before",
        "genre": "Romance",
        "imdb": 7.0,
        "overview": "A teenager's secret love letters are accidentally mailed, turning her world upside down."
    },
    {
        "title": "The Old Guard",
        "genre": "Action",
        "imdb": 6.7,
        "overview": "A group of immortal warriors must fight to protect their secret from being exposed."
    },
    {
        "title": "Bright",
        "genre": "Fantasy",
        "imdb": 6.3,
        "overview": "A human cop and an orc partner patrol a dangerous city filled with magical creatures."
    },
    {
        "title": "Damsel",
        "genre": "Fantasy",
        "imdb": 6.1,
        "overview": "A young woman discovers she was sacrificed to a dragon and must fight for survival."
    },
    {
        "title": "The Kissing Booth",
        "genre": "Romance",
        "imdb": 5.9,
        "overview": "A high school student falls for her best friend's older brother, complicating their friendship."
    },
    {
        "title": "Leave the World Behind",
        "genre": "Thriller",
        "imdb": 6.5,
        "overview": "Two families face uncertainty and fear when a mysterious blackout disrupts modern society."
    },
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "imdb": 8.7,
        "overview": "A team of explorers travel through a wormhole in space to ensure humanity's survival."
    },
    {
        "title": "The Matrix",
        "genre": "Sci-Fi",
        "imdb": 8.7,
        "overview": "A computer hacker discovers that reality is a simulation and joins a rebellion against intelligent machines."
    },
    {
        "title": "Blade Runner 2049",
        "genre": "Sci-Fi",
        "imdb": 8.0,
        "overview": "A young blade runner uncovers a secret that could plunge society into chaos."
    },
    {
        "title": "Edge of Tomorrow",
        "genre": "Sci-Fi",
        "imdb": 7.9,
        "overview": "A soldier relives the same battle against alien invaders over and over again."
    },
    {
        "title": "Arrival",
        "genre": "Sci-Fi",
        "imdb": 7.9,
        "overview": "A linguist works with the military to communicate with mysterious alien visitors."
    },
    {
        "title": "Dune",
        "genre": "Sci-Fi",
        "imdb": 8.0,
        "overview": "A gifted young man must travel to a dangerous desert planet to protect his family's legacy."
    },
    {
        "title": "Ready Player One",
        "genre": "Sci-Fi",
        "imdb": 7.4,
        "overview": "A teenager enters a virtual reality world to compete for a powerful fortune."
    },
    {
        "title": "Oblivion",
        "genre": "Sci-Fi",
        "imdb": 7.0,
        "overview": "A drone repairman discovers shocking truths about his mission on a devastated Earth."
    },
    {
        "title": "Annihilation",
        "genre": "Sci-Fi",
        "imdb": 6.8,
        "overview": "A biologist joins an expedition into a mysterious zone where natural laws do not apply."
    },
    {
        "title": "Elysium",
        "genre": "Sci-Fi",
        "imdb": 6.6,
        "overview": "In a divided future society, a man takes on a dangerous mission to bring equality to Earth."
    },
    {
        "title": "The Midnight Sky",
        "genre": "Sci-Fi",
        "imdb": 5.6,
        "overview": "A lone scientist in the Arctic races to stop astronauts from returning to a ruined Earth."
    },
    {
        "title": "I Am Mother",
        "genre": "Sci-Fi",
        "imdb": 6.7,
        "overview": "A teenage girl raised by a robot begins to question the truth about humanity's extinction."
    },

    # -------------------------
    # 🍥 Anime Section
    # -------------------------

    {
        "title": "Attack on Titan",
        "genre": "Anime",
        "imdb": 9.0,
        "overview": "Humanity fights for survival against gigantic humanoid creatures known as Titans."
    },
    {
        "title": "Demon Slayer",
        "genre": "Anime",
        "imdb": 8.7,
        "overview": "A kind-hearted boy becomes a demon slayer after his family is slaughtered."
    },
    {
        "title": "Death Note",
        "genre": "Anime",
        "imdb": 9.0,
        "overview": "A genius student discovers a notebook that allows him to kill anyone whose name he writes in it."
    },
    {
        "title": "Naruto",
        "genre": "Anime",
        "imdb": 8.4,
        "overview": "A young ninja strives to become the strongest leader of his village."
    },
    {
        "title": "Jujutsu Kaisen",
        "genre": "Anime",
        "imdb": 8.6,
        "overview": "A high school student joins a secret organization to battle deadly curses."
    },
    {
        "title": "One Piece",
        "genre": "Anime",
        "imdb": 8.9,
        "overview": "A rubber-powered pirate sails the seas searching for the ultimate treasure."
    },
    {
        "title": "Blue Lock",
        "genre": "Anime",
        "imdb": 8.2,
        "overview": "A high-intensity soccer training program pushes players to become the ultimate striker."
    },
    {
        "title": "Spy x Family",
        "genre": "Anime",
        "imdb": 8.5,
        "overview": "A spy must build a fake family to complete a dangerous mission."
    },
    {
        "title": "Fullmetal Alchemist: Brotherhood",
        "genre": "Anime",
        "imdb": 9.1,
        "overview": "Two brothers use alchemy in their quest to restore their bodies after a forbidden ritual."
    }
]


# ---------------------------
# Sentiment Analysis Function
# ---------------------------

def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "Positive 😊"
    elif polarity < 0:
        return "Negative 😟"
    else:
        return "Neutral 😐"

# ---------------------------
# AI-Based Recommendation
# ---------------------------

def ai_recommend(genre, mood, min_rating):
    filtered = []

    for movie in Movies:
        if movie["genre"].lower() == genre.lower() and movie["imdb"] >= min_rating:
            sentiment = analyze_sentiment(movie["overview"])

            if mood.lower() in sentiment.lower():
                filtered.append(movie)

    return filtered

# ---------------------------
# Random Recommendation
# ---------------------------

def random_recommend():
    return random.choice(Movies)

# ---------------------------
# Display Function
# ---------------------------

def display_movie(movie):
    sentiment = analyze_sentiment(movie["overview"])

    print("\n🎬 Recommended Movie")
    print("-" * 40)
    print(f"Title: {movie['title']}")
    print(f"Genre: {movie['genre']}")
    print(f"IMDb Rating: {movie['imdb']}")
    print(f"Sentiment of Overview: {sentiment}")
    print("-" * 40)

# ---------------------------
# Main Program
# ---------------------------

def main():
    print("🎥 Welcome to the AI Movie Recommendation System")

    choice = input("Choose recommendation type (AI / Random): ").lower()

    if choice == "ai":
        genre = input("Enter preferred genre: ")
        mood = input("Enter mood (Positive / Negative / Neutral): ")
        min_rating = float(input("Minimum IMDb rating (e.g., 7.5): "))

        results = ai_recommend(genre, mood, min_rating)

        if results:
            for movie in results:
                display_movie(movie)
        else:
            print("❌ No movies found matching your criteria.")

    elif choice == "random":
        movie = random_recommend()
        display_movie(movie)

    else:
        print("❌ Invalid option.")

# Run Program
main()
