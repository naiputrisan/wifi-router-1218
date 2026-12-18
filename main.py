"""Write the router's one-line confession to /output/entry.txt."""

import os

LINE = (
    "I die at your movie's climax on purpose: you named me "
    "PrettyFlyForAWiFi, handed my password to 43 guests, and "
    "thirty seconds unplugged is my only day off."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1-280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        # Local runs outside the grading sandbox may not allow /output.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
