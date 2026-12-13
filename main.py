"""Backwards-compatible entry point: `uv run main.py [USER_ID]`."""

import sys

from memory_library.cli import main

if __name__ == "__main__":
    sys.exit(main(["chat", *sys.argv[1:]]))
