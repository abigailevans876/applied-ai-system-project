# VibeFinder: Explainable Music Recommender

VibeFinder ranks a small music catalog against a listener's genre, mood, and energy preferences. Every recommendation includes its score reasons, and a deterministic evaluation harness checks expected rankings, score ordering, and basic edge cases so changes can be tested reproducibly.

## Original Project

This project extends the Module 3 **Music Recommender Simulation**. The original project represented songs and taste preferences as data, scored songs against a profile, and returned ranked recommendations. This version retains that content-based recommender and adds a repeatable reliability/evaluation system around its behavior.

## How It Works

The recommender gives 2 points for an exact genre match and 1 point for an exact mood match. It adds a weighted similarity score for any numeric preferences supplied (the CLI profiles use energy); it then sorts by score and title and returns the top results with human-readable reasons.

The applied-AI feature is a **reliability and testing system** integrated with the recommender: `python -m src.evaluate` runs known preference cases through the real ranking code and checks expected top results, descending score order, behavior when the requested mood is absent from the catalog, zero-result requests, and that ranking does not reorder the source catalog. This is a transparent, rule-based recommender—not a generative or fine-tuned model.

## Architecture

The human supplies a preference profile, the recommender scores the CSV catalog, and the ranked output returns to the human for review. The evaluation harness runs the same recommender against expected outcomes and guardrail cases; pytest provides regression coverage. The editable source diagram is [diagrams/architecture.mmd](diagrams/architecture.mmd).

## Setup and Run

Requires Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Run the four built-in example profiles:

```bash
python -m src.main
```

Run the reliability harness and automated tests:

```bash
python -m src.evaluate
python -m pytest -q
```

## Reproducible Example Runs

Command:

```bash
python -m src.main
```

Example input profiles and resulting recommendations (the command prints five recommendations for each profile):

```text
Profile: High-Energy Pop
Preferences: {'genre': 'pop', 'mood': 'happy', 'energy': 0.9}
Sunrise City - Score: 4.84
Because: genre match (+2.0); mood match (+1.0); energy similarity (+1.84)

Profile: Chill Lofi
Preferences: {'genre': 'lofi', 'mood': 'chill', 'energy': 0.35}
Library Rain - Score: 5.00
Because: genre match (+2.0); mood match (+1.0); energy similarity (+2.00)

Profile: Conflicting Mood
Preferences: {'genre': 'pop', 'mood': 'sad', 'energy': 0.9}
Gym Hero - Score: 3.94
Because: genre match (+2.0); energy similarity (+1.94)
```

The conflicting profile has no sad song available: the system does not invent a match and still ranks using available preferences. The missing mood is visible in the explanation.

Evaluation command and output:

```text
$ python -m src.evaluate
INFO: Evaluating catalog at .../data/songs.csv
[PASS] High-energy pop: Sunrise City ranked first
[PASS] Chill lofi: Library Rain ranked first
[PASS] Intense rock: Storm Runner ranked first
[PASS] Unavailable mood remains non-fatal: Gym Hero ranked first
[PASS] Zero-result request: k=0 returns an empty list
[PASS] Catalog remains unchanged: ranking does not mutate input song order
Evaluation: 6/6 checks passed
```

Test command and output:

```text
$ python -m pytest -q
......                                                                   [100%]
6 passed
```

## Design Decisions and Trade-offs

- **Keep the scoring explainable:** fixed feature weights make each score easy to inspect and test. They are simple heuristics, not learned weights.
- **Evaluate expected behavior, not subjective taste:** the harness checks stable known outcomes and guardrails. Passing does not prove that a listener will like a recommendation.
- **Keep it local and dependency-light at runtime:** the ranking algorithm and evaluation harness use Python's standard library and local CSV data; pytest is used for regression tests.
- **No external LLM or user history:** this avoids network dependencies and keeps results reproducible, but the system cannot learn from personal listening behavior or understand lyrics and context.

## Testing Summary

The automated suite has **6 tests**, including the original recommender coverage and an integration check for the six-case evaluation harness. The harness currently passes all **6 of 6** checks: three expected genre/mood rankings, an unavailable-mood case, `k=0`, and catalog immutability. It verifies deterministic behavior, not real-world recommendation accuracy; the catalog is synthetic and small.

## Reflection

This project demonstrates how a transparent scoring rule can produce useful, inspectable recommendations while still encoding assumptions through its weights and catalog. Testing concrete cases made missing catalog coverage and the difference between stable software behavior and subjective recommendation quality especially clear.

## Portfolio

**Code:** [VibeFinder on GitHub](https://github.com/abigailevans876/applied-ai-system-project)

**What this project says about me as an AI engineer:** I value AI systems that make their outputs understandable and test their behavior instead of relying on a convincing demo alone. I kept this recommender lightweight and reproducible, and I documented where its small catalog and scoring assumptions can lead to poor recommendations. That reflects a practical approach to building AI: make the system useful, inspectable, and honest about its limits.

## Responsible AI Reflection

See [model_card.md](model_card.md) for limitations and biases, misuse prevention, reliability observations, and AI-collaboration decisions.

## Presentation

A timed 5–7 minute walkthrough with speaker notes is available in [presentation.md](presentation.md). A Loom recording is optional.
