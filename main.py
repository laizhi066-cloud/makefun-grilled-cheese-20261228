"""Grilled cheese, one line, no vague slogans.

Mayo on the outside browns slower than butter, so the cheese
gets time to melt before the crust races ahead of it.
"""

import os

LINE = (
    "Sourdough, mayo-thin outside; inside 60g Gruyère, 40g sharp "
    "cheddar, 1 tsp Dijon; cold pan, low 4 minutes a side, press "
    "once with a mug, rest 60 seconds, then pull."
)

LIMIT = 200


def validate(candidate):
    """One line only, no padding, inside the bounty limit."""
    if candidate.strip() != candidate or "\n" in candidate:
        raise ValueError("line must be single and unpadded")
    if not candidate or len(candidate) > LIMIT:
        raise ValueError("line outside the allowed length")
    return candidate


def main():
    sentence = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print("grilled cheese:", len(sentence), "characters written")


if __name__ == "__main__":
    main()
