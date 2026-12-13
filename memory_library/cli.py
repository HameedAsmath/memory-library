"""Command-line entry point: `memory-library chat [USER_ID]` and `memory-library init-db`."""

import argparse
import asyncio
import sys


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="memory-library",
        description="Memory-enabled chatbot built with DSPy and Qdrant.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    chat = sub.add_parser("chat", help="Start an interactive chat session")
    chat.add_argument("user_id", nargs="?", type=int, default=1, help="Integer user id (default: 1)")

    sub.add_parser("init-db", help="Create the Qdrant collection and payload indexes")

    args = parser.parse_args(argv)

    if args.command == "init-db":
        from memory_library.vectordb import create_memory_collection

        asyncio.run(create_memory_collection())
        return 0

    from memory_library.response_generator import run_chat

    try:
        asyncio.run(run_chat(args.user_id))
    except (KeyboardInterrupt, asyncio.CancelledError, EOFError):
        print("\nExiting...")
    return 0


if __name__ == "__main__":
    sys.exit(main())
