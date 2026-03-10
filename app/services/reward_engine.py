# app/services/reward_engine.py

# Store user preferences in memory (can later move to DB)
# app/services/reward_engine.py

user_preferences = {
    "favorite_song": None,
    "favorite_movie": None,
    "favorite_food": None,
    "favorite_drink": None,
    "favorite_place": None
}

def set_user_preferences(song, movie, food, drink, place):
    user_preferences["favorite_song"] = song
    user_preferences["favorite_movie"] = movie
    user_preferences["favorite_food"] = food
    user_preferences["favorite_drink"] = drink
    user_preferences["favorite_place"] = place

def generate_rewards():
    song = user_preferences["favorite_song"]
    movie = user_preferences["favorite_movie"]
    food = user_preferences["favorite_food"]
    drink = user_preferences["favorite_drink"]
    place = user_preferences["favorite_place"]

    # Prepare links
    spotify_link = f"https://open.spotify.com/search/{song}" if song else None
    youtube_link = f"https://www.youtube.com/results?search_query={song}" if song else None
    imdb_link = f"https://www.imdb.com/find?q={movie}" if movie else None

    # Fun placeholders for food/drink/place (just text for now)
    food_suggestion = f"Try your favorite food: {food}" if food else None
    drink_suggestion = f"Have your favorite drink: {drink}" if drink else None
    place_suggestion = f"Visit: {place}" if place else None

    return {
        "spotify_link": spotify_link,
        "youtube_link": youtube_link,
        "imdb_link": imdb_link,
        "food": food_suggestion,
        "drink": drink_suggestion,
        "place": place_suggestion
    }