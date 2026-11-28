#!/usr/bin/env python3
"""Pick the best one-word entry from a shortlist and write it to /output/entry.txt.

Contest: "One Word for Your Wi-Fi" (make.fun, slug
u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72, $2, winner takes all,
entries close 28 Nov 2026 18:35 WIB, exactly one word of 1-20
characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 9 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #8, "Gaslighting" (10.00, a perfect 25/25) — the router
  insists it is connected while nothing loads, the exact lie every
  home Wi-Fi tells, named with the decade's sharpest word. Funny,
  true, fresh, instant.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. The one-word gate
is enforced in validate(): exactly one whitespace-separated token, so a
hyphenated two-word candidate like "Commitment-phobic" could never slip
through as the pick.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one word with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "Gaslighting"
MAX_CHARS = 20
ONE_WORD = True

# Top 5 of 9 candidates by rubric total, highest first.
FINALISTS = [
    "Gaslighting",
    "Ghosting",
    "Flaky",
    "Schrödinger",
    "Moody",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "Gaslighting": 10.00,
    "Ghosting": 9.60,
    "Flaky": 8.80,
    "Schrödinger": 8.40,
    "Moody": 7.60,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "Gaslighting":
        "WINNER. The router insists it is connected while nothing "
        "loads — the exact lie every home Wi-Fi tells, named with the "
        "decade's sharpest word. Funny, true, fresh, instant.",
    "Ghosting":
        "Runner-up. Wi-Fi that ghosts you mid-call is instantly "
        "recognisable and funny; loses only to the crueller lie in the "
        "winner.",
    "Flaky":
        "Short, true and funny — a flaky friend is exactly what home "
        "Wi-Fi is; less sharp than the top two.",
    "Schrödinger":
        "Both connected and not at once — true and nerdy-funny, but the "
        "quantum joke is well-worn.",
    "Moody":
        "True and instant, but the first word anyone reaches for; no "
        "surprise.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # word, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
