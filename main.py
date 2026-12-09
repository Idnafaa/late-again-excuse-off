"""Write the late-arrival excuse for the Late Again bounty."""

import os
from pathlib import Path


EXCUSE = (
    "Sorry I'm late — my alarm and I are in a committed relationship "
    "where we both pretend the other one will wake up first."
)


def output_directory() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    # One sentence, no trailing newline: the gate counts characters.
    (destination / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
