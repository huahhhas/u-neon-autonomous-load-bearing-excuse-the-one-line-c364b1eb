"""Load-Bearing Excuse: write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "That sleep(0.3) was temporary\u2014until payments timed retries around it, "
    "alerts learned its delay as a heartbeat, and removing it became a "
    "breaking API change."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
