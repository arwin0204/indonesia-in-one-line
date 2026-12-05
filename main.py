#!/usr/bin/env python3
"""Indonesia in One Line — deterministic entry writer.

Writes a single promotional line (at most 280 characters) for Indonesia
to /output/entry.txt, as required by the make.fun bounty
"u-rainaaprilia-indonesia-in-one-line-13ce195d".

The program is fully deterministic: no clock, no randomness, no network.
It holds a small pool of hand-written candidate lines and picks the best
one with a fixed scoring rule that mirrors the published judge brief:

  1. the line must plainly promote Indonesia through its beaches,
     mountains, food, culture or people;
  2. concrete sensory detail (something to see, taste, hear or stand
     in) beats a stack of adjectives;
  3. a call to book the ticket now;
  4. every word carries weight — filler is penalised;
  5. a fresh, first-hand voice beats travel-advert cliche.

The winning line is written verbatim to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280

# Hand-written candidate lines, each at most 280 characters.
CANDIDATES = [
    "Stand barefoot on Bali's black sand at dawn — salt on your lips, "
    "volcanoes on the horizon, sizzling satay on a street cart behind "
    "you. Indonesia doesn't ask you to visit. It dares you to leave.",

    "Wake in a bamboo hut above Ubud's rice terraces to roosters, "
    "incense and the smell of fresh kopi, then ride down to a beach "
    "where the water is warmer than the air. Indonesia — book the "
    "ticket.",

    "One morning on Komodo: pink sand under your feet, manta rays "
    "gliding beneath your snorkel, a fisherman grilling the catch for "
    "lunch — Indonesia is the place your camera roll has waited for.",

    "Climb Mount Bromo before sunrise, watch the sea of sand turn gold, "
    "then eat hot bakso from a roadside stall as the mist lifts. "
    "Indonesia is not a holiday. It is the morning you will remember.",

    "Sip sweet teh botol on a Jakarta train as gamelan drifts from a "
    "warung radio, then step off into a city that never stops feeding "
    "you. Come hungry — Indonesia does the rest.",
]

# Concrete, sensory words the judge brief rewards: things a reader can
# see, taste, hear, smell or stand in.
SENSORY_WORDS = {
    "barefoot", "black", "sand", "dawn", "salt", "lips", "volcanoes",
    "horizon", "sizzling", "satay", "street", "cart", "roosters",
    "incense", "smell", "kopi", "rice", "terraces", "bamboo", "hut",
    "warmer", "water", "air", "pink", "feet", "manta", "rays",
    "snorkel", "fisherman", "grilling", "catch", "lunch", "camera",
    "climb", "sunrise", "sea", "gold", "bakso", "roadside", "stall",
    "mist", "morning", "sweet", "teh", "botol", "train", "gamelan",
    "warung", "radio", "city", "feeding", "hungry", "beach",
}

# Filler and travel-advert cliche: words that carry no picture.
FILLER_WORDS = {
    "amazing", "beautiful", "wonderful", "stunning", "incredible",
    "paradise", "tropical", "hidden", "gem", "breathtaking", "magical",
    "unforgettable", "once", "lifetime", "dream", "perfect", "best",
    "discover", "explore", "experience", "journey", "adventure",
}

# Words that carry the call to action: booking the trip now.
ACTION_WORDS = {"book", "ticket", "come", "leave", "visit", "dares"}


def score(line: str) -> float:
    """Deterministic quality score for one candidate line."""
    words = [w.strip("—.,;:!?\"'").lower() for w in line.split()]
    n = len(words)
    if n == 0:
        return -1e9

    sensory = sum(1 for w in words if w in SENSORY_WORDS)
    filler = sum(1 for w in words if w in FILLER_WORDS)
    action = sum(1 for w in words if w in ACTION_WORDS)
    # Indonesia must be named: a line about anywhere else loses.
    names_indonesia = "indonesia" in words

    # Sensory density is the heart of the brief; filler costs double;
    # a direct call to book is worth a little; very short lines say
    # too little, very long ones dilute. Sweet spot: 30-45 words.
    length_bonus = 1.0 if 30 <= n <= 45 else 0.5
    return (
        (10.0 * sensory / n)
        - (20.0 * filler / n)
        + (5.0 * action / n)
        + length_bonus
        + (100.0 if names_indonesia else -100.0)
    )


def pick_line() -> str:
    """Return the highest-scoring candidate; ties go to the earliest."""
    best = None
    best_score = None
    for line in CANDIDATES:
        if len(line) > MAX_CHARS:
            continue
        s = score(line)
        if best_score is None or s > best_score:
            best, best_score = line, s
    if best is None:
        raise ValueError("no candidate fits the 280-character cap")
    return best


def main() -> None:
    line = pick_line()
    assert 1 <= len(line) <= MAX_CHARS, "line must be 1-280 characters"
    assert line.strip(), "line must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
