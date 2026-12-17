"""Cron Job Confessions entry: one excuse, written exactly as judged."""

import os

LINE = (
    "I scheduled the monthly log cleanup every minute; evidence of 43,199 "
    "extra runs deleted itself right on schedule."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
