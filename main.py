"""Perfect grilled cheese, written as one recipe line.

Cold pan, low heat, mayo outside: the crust waits for the melt.
"""

import os

LINE = (
    "Sourdough, mayo-thin outside; inside 60g Gruyère, 40g sharp "
    "cheddar, 1 tsp Dijon; cold pan, low 4 minutes a side, press "
    "once with a mug, rest 60 seconds, then pull."
)

LIMIT = 200


def check(text):
    if "\n" in text or text.strip() != text:
        raise ValueError("single unpadded line")
    if not text or len(text) > LIMIT:
        raise ValueError("outside the length limit")
    return text


def main() -> None:
    # Validate before writing so a bad line never reaches the judge.
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("grilled cheese entry:", len(line), "chars")


if __name__ == "__main__":
    main()
