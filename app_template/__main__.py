"""Command-line entry point for the app template."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="A minimal Python app template.")
    parser.add_argument("--name", default="World", help="name to greet")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
