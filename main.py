#!/usr/bin/env python3
"""Competition entry: The Houseplant's Complaint, One Line."""

import os
import pathlib

# The final one-line complaint: first person as the plant, ironic twist.
LINE = "Still alive, thanks for asking - that was rhetorical. I've started drooping toward the neighbor's window; they wave back."


def output_dir() -> pathlib.Path:
    """Resolve the output directory."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return pathlib.Path(env)
    return pathlib.Path(__file__).resolve().parent


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {entry}")


if __name__ == "__main__":
    main()
