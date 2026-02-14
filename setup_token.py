#!/usr/bin/env python3
"""Set up the Anthropic API token for local development."""

import os
import sys

ENV_FILE = ".env"
ENV_EXAMPLE = ".env.example"
KEY_NAME = "ANTHROPIC_API_KEY"


def main():
    if os.path.exists(ENV_FILE):
        print(f"{ENV_FILE} already exists.")
        overwrite = input("Overwrite? [y/N]: ").strip().lower()
        if overwrite != "y":
            print("Aborted.")
            return

    api_key = input(f"Enter your Anthropic API key ({KEY_NAME}): ").strip()
    if not api_key:
        print("Error: API key cannot be empty.", file=sys.stderr)
        sys.exit(1)

    if not api_key.startswith("sk-ant-"):
        print("Warning: Key does not start with 'sk-ant-'. Proceeding anyway.")

    with open(ENV_FILE, "w") as f:
        f.write(f"{KEY_NAME}={api_key}\n")

    print(f"Token saved to {ENV_FILE}")


if __name__ == "__main__":
    main()
