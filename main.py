"""Write the one line to a boss that would never be sent."""

import os

LINE = (
    "Per your 2 a.m. 'quick question': I renamed final_v7_REAL, watched my "
    "idea return in the all-hands with your name on it, and typed 'Great catch!'"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
