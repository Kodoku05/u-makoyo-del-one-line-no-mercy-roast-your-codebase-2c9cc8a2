"""Write one deterministic codebase roast."""

import os
from pathlib import Path


ROAST = "Your codebase is a 4,000-line utils.js, a 'temporary' hack from 2020 with its own microservice, and a TODO saying 'fix before launch' — launch was in 2021."


def main():
    if not 1 <= len(ROAST) <= 180 or not ROAST.strip() or len(ROAST.splitlines()) != 1 or "\r" in ROAST or "\n" in ROAST:
        raise SystemExit("Roast must be one nonblank line of 1–180 characters")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ROAST.encode("utf-8"))


if __name__ == "__main__":
    main()
