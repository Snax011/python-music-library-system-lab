class Song:
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    artists_count = artist_count

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        self.add_song_to_count()
        self.add_to_genres(self.genre)
        self.add_to_artists(self.artist)
        self.add_to_genre_count(self.genre)
        self.add_to_artists_count(self.artist)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre=None):
        value = genre if genre is not None else getattr(cls, "genre", None)
        if value is not None and value not in cls.genres:
            cls.genres.append(value)

    @classmethod
    def add_to_artists(cls, artist=None):
        value = artist if artist is not None else getattr(cls, "artist", None)
        if value is not None and value not in cls.artists:
            cls.artists.append(value)

    @classmethod
    def add_to_genre_count(cls, genre=None):
        value = genre if genre is not None else getattr(cls, "genre", None)
        if value is None:
            return
        cls.genre_count[value] = cls.genre_count.get(value, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist=None):
        value = artist if artist is not None else getattr(cls, "artist", None)
        if value is None:
            return
        cls.artist_count[value] = cls.artist_count.get(value, 0) + 1
        cls.artists_count = cls.artist_count

    # Alias for instruction wording that uses artists_count (plural).
    add_to_artist_count = add_to_artists_count
