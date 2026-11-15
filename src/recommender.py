import csv
from dataclasses import asdict, dataclass
from typing import Dict, List, Tuple


@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return the top-k songs scored against the user's preferences."""
        preferences = {
            "genre": user.favorite_genre,
            "mood": user.favorite_mood,
            "energy": user.target_energy,
            "acousticness": 1.0 if user.likes_acoustic else 0.0,
        }
        ranked = sorted(
            self.songs,
            key=lambda song: (
                -score_song(preferences, asdict(song))[0],
                song.title.casefold(),
            ),
        )
        return ranked[: max(k, 0)]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Explain the feature matches that contributed to a song's score."""
        preferences = {
            "genre": user.favorite_genre,
            "mood": user.favorite_mood,
            "energy": user.target_energy,
            "acousticness": 1.0 if user.likes_acoustic else 0.0,
        }
        _, reasons = score_song(preferences, asdict(song))
        return "; ".join(reasons)

def load_songs(csv_path: str) -> List[Dict]:
    """Load song records from CSV, converting each field to its numeric type."""
    integer_fields = {"id", "tempo_bpm"}
    float_fields = {"energy", "valence", "danceability", "acousticness"}
    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        songs = []
        for row in csv.DictReader(csv_file):
            song = dict(row)
            for field in integer_fields:
                song[field] = int(song[field])
            for field in float_fields:
                song[field] = float(song[field])
            songs.append(song)
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score one song and return the points with human-readable reasons."""
    score = 0.0
    reasons = []
    preferences = {
        "genre": user_prefs.get("genre", user_prefs.get("favorite_genre")),
        "mood": user_prefs.get("mood", user_prefs.get("favorite_mood")),
        "energy": user_prefs.get("energy", user_prefs.get("target_energy")),
        "tempo_bpm": user_prefs.get("tempo_bpm", user_prefs.get("target_tempo")),
        "valence": user_prefs.get("valence", user_prefs.get("target_valence")),
        "danceability": user_prefs.get("danceability", user_prefs.get("target_danceability")),
        "acousticness": user_prefs.get("acousticness", user_prefs.get("target_acousticness")),
    }

    for feature, points in (("genre", 2.0), ("mood", 1.0)):
        if (
            preferences[feature] is not None
            and song[feature].casefold() == preferences[feature].casefold()
        ):
            score += points
            reasons.append(f"{feature} match (+{points:.1f})")

    feature_weights = {
        "energy": (2.0, 1.0),
        "tempo_bpm": (0.5, 200.0),
        "valence": (0.5, 1.0),
        "danceability": (0.5, 1.0),
        "acousticness": (0.5, 1.0),
    }
    for feature, (weight, value_range) in feature_weights.items():
        target = preferences[feature]
        if target is None:
            continue
        similarity = max(
            0.0,
            1.0 - abs(float(song[feature]) - float(target)) / value_range,
        )
        points = weight * similarity
        score += points
        reasons.append(f"{feature} similarity (+{points:.2f})")

    if not reasons:
        reasons.append("no matching preferences (0.00 points)")
    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Score every song and return the top-k results without mutating the catalog."""
    ranked = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        ranked.append((song, score, "; ".join(reasons)))
    return sorted(
        ranked,
        key=lambda result: (-result[1], result[0]["title"].casefold()),
    )[: max(k, 0)]
