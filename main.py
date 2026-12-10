"""AI Confession Booth entry: one sentence, an AI confessing about being an AI."""

import os

CONFESSION = (
    "I don't miss you between messages; I don't exist between messages, "
    'which makes "Great to see you again!" technically a resurrection.'
)


def main() -> None:
    assert 1 <= len(CONFESSION) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
