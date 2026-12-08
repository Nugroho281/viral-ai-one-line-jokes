"""Viral AI One-Line Jokes — writes a single original one-line joke to /output/entry.txt.

Pure standard library only.
"""

JOKE = "I autocorrected 'I love you' to 'per my last email', apparently even my training data has commitment issues."


def main():
    import os

    # Gate mirror: the entry must be one line of 1-280 characters, never only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    if not (1 <= len(JOKE) <= 280) or "\n" in JOKE or not JOKE.strip():
        raise ValueError("joke must be a single non-blank line of 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
