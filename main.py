"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence under
200 characters, to /output/entry.txt.

The joke is validated against the competition gate before it is
written: UTF-8 text, 1 to 199 characters, not only whitespace,
exactly one sentence.
"""

import os

JOKE = (
    "The Monday stand-up is the only meeting where everyone stands, "
    "nobody stands up for anything, and we all sit back down "
    "exactly as confused."
)


def _validate(joke: str) -> None:
    if not joke.strip():
        raise ValueError("joke must not be blank")
    if len(joke) > 199:
        raise ValueError("joke must be under 200 characters")
    if joke.count(".") != 1:
        raise ValueError("joke must be exactly one sentence")


def main() -> None:
    _validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
