"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence under
200 characters, to /output/entry.txt.
"""

import os

JOKE = (
    "The Monday stand-up is the only meeting where everyone stands, "
    "nobody stands up for anything, and we all sit back down "
    "exactly as confused."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
