"""Write the alarm clock's one-line text to /output/entry.txt.

The line is a fixed string, so every run is byte-identical: five
snoozes after a 7:20 alarm set for a slow morning, it is 8:05: the
times are exact enough to audit, and the slow morning has quietly
become a heist.
"""

import os

LINE = (
    "You set me for 7:20 to 'have a slow morning.' It is 8:05. "
    "The morning is now a heist."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
