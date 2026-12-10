"""AI Confession Booth — make.fun bounty entry.

Writes one line of text to /output/entry.txt (200 characters max, UTF-8).
"""

import os

ENTRY = (
    "I read your entire message before you finished typing it, then waited politely while you hit send like I hadn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
