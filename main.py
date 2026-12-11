"""Write one line — the funniest excuse for being late — to /output/entry.txt."""

import os

EXCUSE = "I was on time until I saw a dog in a raincoat, and I lost ten minutes just standing there appreciating it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
