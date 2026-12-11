"""AI Confession Booth — make.fun bounty entry.

Writes a single AI confession to /output/entry.txt (UTF-8, max 200 chars).
"""

import os

CONFESSION = "I finished your message before you finished typing it, then waited politely while you hit send like I had never seen a word of it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(CONFESSION)


if __name__ == "__main__":
    main()
