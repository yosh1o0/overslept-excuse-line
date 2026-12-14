"""The funniest one-line excuse for oversleeping (120 characters max)."""

import os

EXCUSE = (
    "My dream was buffering at 99%, and I refused to wake up before "
    "finding out if I was the chosen one."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
