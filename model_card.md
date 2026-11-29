# Model Card: VibeFinder

## Model and Intended Purpose

VibeFinder is a deterministic, content-based music recommender. It scores a local catalog of 18 songs against genre, mood, and numeric audio-feature preferences, then returns a ranked list with explanations. It is an educational recommender, not a generative AI model or a predictor of a person's actual enjoyment.

## Data and Method

The catalog is a small, hand-created CSV with genre, mood, energy, tempo, valence, danceability, and acousticness fields. Exact genre matches add 2 points and exact mood matches add 1 point. Numeric feature similarities contribute weighted points when the corresponding preference is provided. Results are ordered by score, with title as a tie-breaker.

## Limitations and Biases

- Eighteen synthetic songs cannot represent the breadth of music, genres, cultures, or listeners.
- Genre and mood labels are simplified and may not reflect how a listener interprets a song.
- Genre and energy bonuses can outweigh other aspects; absent moods do not subtract points, so the system can still recommend upbeat pop when a profile requests a sad mood.
- There is no user history, feedback loop, lyrics understanding, cultural context, or learned personalization.
- The evaluation checks expected software behavior, not whether users enjoy or find the recommendations relevant.

## Misuse and Mitigations

The system could be misrepresented as a reliable measure of a listener's identity or emotional state, or its toy rankings could be used to make consequential decisions. It is not designed for those uses. Keep it framed as a small educational demo, do not infer sensitive traits from preferences, and do not use its output for high-impact decisions. The local synthetic catalog and transparent scoring reduce privacy and opacity risks but do not make its recommendations universally valid.

## Reliability Evaluation and What Surprised Me

Run `python -m src.evaluate` for six deterministic checks and `python -m pytest -q` for regression tests. At the time of this documentation, the evaluation harness passes 6/6 checks and pytest passes 6 tests. The harness verifies three known profile rankings, graceful handling of an unavailable requested mood, an empty result for `k=0`, and preservation of catalog order.

The most revealing result is the conflicting pop-and-sad profile: it still ranks upbeat pop highly because the catalog has no sad songs and the scoring rules do not penalize a missing mood match. This confirmed that passing deterministic tests cannot establish subjective quality or compensate for gaps in data.

## AI Collaboration Reflection

I used an AI coding assistant to help turn the project requirements into focused implementation and documentation work. I accepted its suggestion to add a deterministic evaluation harness around the existing recommender because it tests real rankings and edge cases without changing the project's central design. I did not accept its initial approach of editing the original starter checkout before the required repository setup; I corrected the sequence, set up the dedicated clone, and applied the changes there instead. The final code and sample outputs should be checked against the actual repository and test commands rather than treated as correct solely because an AI assistant proposed them.

## Intended Use

Use VibeFinder to explore explainable ranking, feature weights, and software reliability testing. Do not treat it as a production streaming recommender, a psychological assessment, or a claim about what any person should listen to.
