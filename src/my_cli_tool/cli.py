"""Command-line entry point for my-cli-tool."""

import argparse

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="my-cli-tool",
        description="A small command-line toolbox.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )

    sub = parser.add_subparsers(dest="command", required=True)

    hello = sub.add_parser("hello", help="print a greeting")
    hello.add_argument("name", nargs="?", default="world", help="who to greet")

    add = sub.add_parser("add", help="sum a list of integers")
    add.add_argument("numbers", nargs="+", type=int, help="integers to sum")

    return parser


def main(argv=None) -> int:
    """Run the CLI and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "hello":
        print(f"Hello, {args.name}!")
    elif args.command == "add":
        print(sum(args.numbers))
    else:  # pragma: no cover - argparse already rejects unknown commands
        parser.error(f"unknown command: {args.command}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
