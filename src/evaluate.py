"""Run deterministic quality and guardrail checks for VibeFinder."""

import logging
from pathlib import Path

from .recommender import load_songs, recommend_songs


LOGGER = logging.getLogger(__name__)
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "songs.csv"

PROFILE_CASES = (
    (
        "High-energy pop",
        {"genre": "pop", "mood": "happy", "energy": 0.90},
        "Sunrise City",
    ),
    (
        "Chill lofi",
        {"genre": "lofi", "mood": "chill", "energy": 0.35},
        "Library Rain",
    ),
    (
        "Intense rock",
        {"genre": "rock", "mood": "intense", "energy": 0.90},
        "Storm Runner",
    ),
    (
        "Unavailable mood remains non-fatal",
        {"genre": "pop", "mood": "sad", "energy": 0.90},
        "Gym Hero",
    ),
)


def run_evaluation(songs=None):
    """Print evaluation results and return the number of failed checks."""
    if songs is None:
        songs = load_songs(str(DATA_PATH))

    passed = 0
    total = 0
    original_order = [song["id"] for song in songs]

    for case_name, profile, expected_title in PROFILE_CASES:
        results = recommend_songs(profile, songs, k=5)
        actual_title = results[0][0]["title"] if results else None
        is_ordered = all(
            results[index][1] >= results[index + 1][1]
            for index in range(len(results) - 1)
        )
        succeeded = actual_title == expected_title and is_ordered
        detail = (
            f"{actual_title} ranked first"
            if succeeded
            else f"expected {expected_title}, got {actual_title}"
        )
        passed += _report(case_name, succeeded, detail)
        total += 1

    recommendations = recommend_songs(
        {"genre": "pop", "mood": "happy", "energy": 0.90},
        songs,
        k=0,
    )
    succeeded = recommendations == []
    passed += _report(
        "Zero-result request",
        succeeded,
        "k=0 returns an empty list" if succeeded else "k=0 returned results",
    )
    total += 1

    succeeded = [song["id"] for song in songs] == original_order
    passed += _report(
        "Catalog remains unchanged",
        succeeded,
        "ranking does not mutate input song order"
        if succeeded
        else "ranking changed input song order",
    )
    total += 1

    failed = total - passed
    summary = f"Evaluation: {passed}/{total} checks passed"
    print(summary)
    return failed


def _report(name, succeeded, detail):
    status = "PASS" if succeeded else "FAIL"
    print(f"[{status}] {name}: {detail}")
    if succeeded:
        return 1
    LOGGER.warning("%s: %s", name, detail)
    return 0


def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    LOGGER.info("Evaluating catalog at %s", DATA_PATH)
    return 1 if run_evaluation() else 0


if __name__ == "__main__":
    raise SystemExit(main())
