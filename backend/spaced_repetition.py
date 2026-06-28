from __future__ import annotations
from datetime import date, timedelta
from .database import Card, Session


def sm2_update(card: Card, quality: int) -> None:
    """Apply SM-2 algorithm in-place. quality is 0–5."""
    ef = card.ease_factor
    # Ease factor delta is the same regardless of correct/wrong
    ef_delta = 0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)
    new_ef = max(1.3, ef + ef_delta)

    if quality < 3:
        # Wrong answer: reset interval, keep ease updated
        card.repetitions = 0
        card.interval = 1
    else:
        # Correct answer: grow interval
        if card.repetitions == 0:
            new_interval = 1
        elif card.repetitions == 1:
            new_interval = 6
        else:
            new_interval = round(card.interval * ef)
        card.interval = min(new_interval, 365)
        card.repetitions += 1

    card.ease_factor = round(new_ef, 4)
    card.last_quality = quality
    card.next_review = date.today() + timedelta(days=card.interval)
    card.status = "active"
