#!/usr/bin/env python3
"""Basic example using the Anthropic API."""

import anthropic
from dotenv import load_dotenv

load_dotenv()


def main():
    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello, Claude!"}],
    )
    print(message.content[0].text)


if __name__ == "__main__":
    main()
