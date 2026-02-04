# Music Library for Jarvis Voice Assistant
# Maps song names to their YouTube/web URLs

music = {
    # Pop Hits
    "shape of you": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "blinding lights": "https://www.youtube.com/watch?v=4NRXx6U8ABQ",
    "dance monkey": "https://www.youtube.com/watch?v=q0hyYWKXF0Q",
    "uptown funk": "https://www.youtube.com/watch?v=OPf0YbXqDm0",
    "happy": "https://www.youtube.com/watch?v=ZbZSe6N_BXs",
    
    # Rock Classics
    "bohemian rhapsody": "https://www.youtube.com/watch?v=fJ9rUzIMcZQ",
    "stairway to heaven": "https://www.youtube.com/watch?v=QkF3oxziUI4",
    "hotel california": "https://www.youtube.com/watch?v=BciS5krYL80",
    "sweet child o mine": "https://www.youtube.com/watch?v=1w7OgIMMRc4",
    
    # Electronic/EDM
    "faded": "https://www.youtube.com/watch?v=60ItHLz5WEA",
    "alone": "https://www.youtube.com/watch?v=1-xGerv5FOk",
    "titanium": "https://www.youtube.com/watch?v=JRfuAukYTKg",
    
    # Bollywood
    "tum hi ho": "https://www.youtube.com/watch?v=Umqb9KENgmk",
    "kal ho naa ho": "https://www.youtube.com/watch?v=g0eO74UmRBs",
    "chaiyya chaiyya": "https://www.youtube.com/watch?v=WKX5x3KZXfY",
    
    # Motivational
    "eye of the tiger": "https://www.youtube.com/watch?v=btPJPFnesV4",
    "lose yourself": "https://www.youtube.com/watch?v=_Yhyp-_hX2s",
    "stronger": "https://www.youtube.com/watch?v=Xn676-fLq7I",
}

def get_song_url(song_name):
    """
    Get the URL for a song by its name.
    Returns None if song is not found.
    """
    return music.get(song_name.lower())

def list_songs():
    """
    Returns a list of all available song names.
    """
    return list(music.keys())
