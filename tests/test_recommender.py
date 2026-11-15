from src.recommender import (
    Recommender,
    Song,
    UserProfile,
    load_songs,
    recommend_songs,
    score_song,
)

def make_small_recommender() -> Recommender:
    songs = [
        Song(
            id=1,
            title="Test Pop Track",
            artist="Test Artist",
            genre="pop",
            mood="happy",
            energy=0.8,
            tempo_bpm=120,
            valence=0.9,
            danceability=0.8,
            acousticness=0.2,
        ),
        Song(
            id=2,
            title="Chill Lofi Loop",
            artist="Test Artist",
            genre="lofi",
            mood="chill",
            energy=0.4,
            tempo_bpm=80,
            valence=0.6,
            danceability=0.5,
            acousticness=0.9,
        ),
    ]
    return Recommender(songs)


def test_recommend_returns_songs_sorted_by_score():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    results = rec.recommend(user, k=2)

    assert len(results) == 2
    # Starter expectation: the pop, happy, high energy song should score higher
    assert results[0].genre == "pop"
    assert results[0].mood == "happy"


def test_explain_recommendation_returns_non_empty_string():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    song = rec.songs[0]

    explanation = rec.explain_recommendation(user, song)
    assert isinstance(explanation, str)
    assert explanation.strip() != ""


def test_load_songs_converts_numeric_values():
    songs = load_songs("data/songs.csv")

    assert len(songs) == 18
    assert isinstance(songs[0]["id"], int)
    assert isinstance(songs[0]["tempo_bpm"], int)
    assert isinstance(songs[0]["energy"], float)


def test_score_song_returns_points_and_explanations():
    songs = load_songs("data/songs.csv")
    score, reasons = score_song(
        {"genre": "pop", "mood": "happy", "energy": 0.8},
        songs[0],
    )

    assert score == 4.96
    assert reasons == [
        "genre match (+2.0)",
        "mood match (+1.0)",
        "energy similarity (+1.96)",
    ]


def test_recommend_songs_ranks_top_k_without_mutating_catalog():
    songs = load_songs("data/songs.csv")
    original_order = [song["id"] for song in songs]
    recommendations = recommend_songs(
        {"genre": "pop", "mood": "happy", "energy": 0.8},
        songs,
        k=5,
    )

    assert [result[0]["title"] for result in recommendations] == [
        "Sunrise City",
        "Gym Hero",
        "Rooftop Lights",
        "Pocket Parade",
        "Night Drive Loop",
    ]
    assert all(
        recommendations[index][1] >= recommendations[index + 1][1]
        for index in range(len(recommendations) - 1)
    )
    assert [song["id"] for song in songs] == original_order
