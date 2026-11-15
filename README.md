# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Real-world services such as Spotify and YouTube Music learn from signals like likes, skips, plays, replays, and playlist additions. Collaborative filtering uses patterns in what many users listen to (including users with similar behavior), while content-based filtering compares a song's attributes with a listener's preferences. Large services can combine both approaches. This simulator will prioritize content-based matching so its recommendations are easy to explain. The catalog now has 18 songs; the eight additions introduce folk, reggae, metal, country, funk, classical, house, and blues, as well as moods not in the starter catalog.

### Features and Algorithm Recipe

- **`Song`:** `id`, `title`, `artist`, `genre`, `mood`, `energy`, `tempo_bpm`, `valence`, `danceability`, and `acousticness` (the attributes available in `data/songs.csv`).
- **Example `UserProfile` dictionary:** `{"genre": "rock", "mood": "intense", "energy": 0.82, "tempo_bpm": 140, "valence": 0.55, "danceability": 0.65, "acousticness": 0.20}`. Likes and skips can be tracked separately as feedback or used to exclude songs the listener has already heard.
- **Profile critique:** the genre and mood targets make intense rock distinct from chill lofi, and energy/tempo targets reinforce that contrast. Exact category matches can make a profile too narrow if they are used as hard filters, so this recipe scores every song instead; a different genre with a similar sound can still rank well. Energy and valence help describe intensity and positivity, but they do not capture every listener's idea of a musical "vibe." Tempo, danceability, acousticness, and the categorical labels add context, and personal listening feedback would be needed to refine the profile.
- **Scoring one song:** add **2 points** for an exact genre match and **1 point** for an exact mood match. For each numeric feature, calculate similarity as `max(0, 1 - abs(song_value - target_value) / feature_range)`. The range is 1 for energy, valence, danceability, and acousticness, and 200 BPM for tempo. Add **2 × energy similarity**, plus **0.5 × similarity** each for tempo, valence, danceability, and acousticness when the profile includes those preferences. This rewards closeness rather than merely high or low values, keeps genre more influential than mood, and lets audio-feature similarity distinguish songs within and across genres.
- **Ranking a list:** score every song in the CSV, use Python's `sorted()` to return a new list ordered by score from highest to lowest (breaking ties by title), and return the top `k` without changing the catalog's order. Unlike `.sort()`, which sorts a list in place, `sorted()` leaves its input unchanged. Scoring evaluates one song against a profile; ranking compares those scores to produce an ordered list.
- **Data flow:** `Input (UserProfile preferences) → Process (read and score each Song) → Sort scores → Output (top-k recommendations)`.
- **Expected bias:** the 2-point genre bonus can over-prioritize genre and hide a great mood match in another genre. Exact labels can also oversimplify artists and listeners, while this small, hand-created catalog and its audio-feature values may not represent the full range of music or how people experience it.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Output from `python -m src.main`:

```
Loaded songs: 18

Top recommendations:

Sunrise City - Score: 4.96
Because: genre match (+2.0); mood match (+1.0); energy similarity (+1.96)

Gym Hero - Score: 3.74
Because: genre match (+2.0); energy similarity (+1.74)

Rooftop Lights - Score: 2.92
Because: mood match (+1.0); energy similarity (+1.92)

Pocket Parade - Score: 1.98
Because: energy similarity (+1.98)

Night Drive Loop - Score: 1.90
Because: energy similarity (+1.90)
```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

I compared High-Energy Pop, Chill Lofi, Deep Intense Rock, and a conflicting pop/sad profile. Their top songs changed with the preferences: *Sunrise City* led for pop, *Library Rain* for lofi, and *Storm Runner* for rock. The pop/sad profile still ranked upbeat pop songs highly because no song in the catalog has a sad mood, and the genre and energy bonuses are positive rather than penalties for a mismatch.

I also tried halving the genre bonus from 2 points to 1 and doubling the energy weight from 2 to 4. Energetic songs outside the preferred genre became more competitive, while matching genre mattered less. Lofi songs still ranked strongly for the Chill Lofi profile because they matched both genre and mood. The experiment showed that weights change the order, but cannot make up for missing songs or moods.

---

## Limitations and Risks

The recommender uses a small catalog of 18 hand-created songs, so it cannot represent the range of music or listeners. It compares simple labels and audio features; it does not understand lyrics, cultural context, or a listener's personal meaning of a song. Exact genre matches and energy similarity can outweigh mood, and a missing mood does not subtract points, as the pop/sad profile showed. Recommendations may therefore repeat familiar styles or seem wrong for mixed or unusual preferences. The system has no real listening history or feedback to learn from users.

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this
