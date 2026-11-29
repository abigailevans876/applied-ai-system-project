# VibeFinder: 6-Minute Presentation

Use the slide bullets as on-screen content and the notes as a speaking guide. The demo commands are runnable from the repository root. Personalize the first-person reflection before presenting.

## Slide 1 — VibeFinder (0:40)

**On screen**

- Explainable music recommender
- Module 3 project extended with reliability evaluation
- Local, deterministic, and testable

**Speaker notes**

Hi, this is VibeFinder, an explainable music recommender. It takes a small catalog of songs and ranks them against a listener's preferences. My starting point was the Module 3 Music Recommender Simulation. For this applied-AI project, I kept its content-based scoring approach and added a repeatable evaluation harness. The goal was to make the recommendations easy to inspect and to demonstrate their behavior with actual tests, rather than only showing a convincing example.

## Slide 2 — The Original Project and Extension (0:50)

**On screen**

- Original: song and profile data, scoring, ranking
- Extension: expected-result checks and guardrails
- No external model or network dependency

**Speaker notes**

The original project represented songs and user taste profiles as data, then assigned scores and ranked the catalog. I extended that system with reliability checks that call the same recommendation code used by the app. I chose this over adding a generative model because the core problem is ranking songs from known features. A deterministic evaluator is a better fit: it is local, quick to run, and produces repeatable evidence. This system is a small rule-based recommender, not a fine-tuned language model.

## Slide 3 — Architecture and Scoring (1:00)

**On screen**

- Input: genre, mood, energy
- Catalog: 18 synthetic songs
- Score, rank, explain, return to human
- Diagram: `diagrams/architecture.mmd`

**Speaker notes**

The user supplies a genre, mood, and energy profile. The recommender scores each row in the local CSV catalog, sorts by score, and returns recommendations with reasons. An exact genre match adds two points and an exact mood match adds one. Numeric feature preferences add weighted similarity points; the built-in profiles use energy. The output shows both the total and the contributing matches. A person reviews the result. The same recommender is exercised by the evaluation harness, and pytest provides regression coverage. The Mermaid file in the diagrams folder shows these components and data flows.

## Slide 4 — End-to-End Demo (1:20)

**On screen**

```bash
python -m src.main
```

**Speaker notes**

I’ll run the app from the repository root. The high-energy pop profile ranks Sunrise City first with a score of 4.84, with genre, mood, and energy similarity shown as reasons. The chill lofi profile ranks Library Rain first with a score of 5.00. These results change because the preference profiles change.

The conflicting profile requests pop and a sad mood. There is no sad song in this small catalog, so the system does not claim a mood match. Gym Hero ranks first because it matches the genre and has high energy. That is a useful example of how a transparent score can still produce a result a listener might not want. The explanation lets us see why it happened instead of treating the ranking as a black box.

## Slide 5 — Reliability Evidence (0:55)

**On screen**

```bash
python -m src.evaluate
python -m pytest -q
```

- Evaluation harness: 6/6 checks passed
- Regression tests: 6 passed
- Stable behavior is not the same as user satisfaction

**Speaker notes**

The evaluation command checks three expected top recommendations, the missing-mood case, that a zero-result request returns an empty list, and that ranking does not mutate the source catalog. It currently reports six out of six checks passed. The pytest suite reports six tests passed. These checks show that the code follows expected behavior for these cases; they do not prove that people will like the recommendations. That distinction is important when evaluating AI systems.

## Slide 6 — Limitations, Responsibility, and Learning (1:00)

**On screen**

- 18 synthetic songs; simplified labels
- No listening history, feedback, or cultural context
- Use as an educational demo, not consequential advice
- See `model_card.md`

**Speaker notes**

The catalog contains only eighteen hand-created songs, has uneven coverage, and does not represent the diversity of music or listeners. Genre and mood labels are simplified. The recommender has no listening history or feedback loop and does not understand lyrics or cultural context. I would not use it to infer sensitive traits or make high-impact decisions.

The most useful surprise was the pop-and-sad example: a missing mood match does not subtract points, so genre and energy still drive the result. It taught me that passing tests verifies defined software behavior, not the assumptions behind that behavior. I used an AI coding assistant during development, accepted its suggestion to add focused evaluation checks, and rejected its initial approach of editing the original checkout before setting up the required dedicated repository. Overall, this project taught me to pair an explainable system with reproducible tests and clear limits. Thank you.

**Total planned time: 5 minutes 45 seconds.**
