# CLAUDE.md

This file provides context for Claude Code when working in this repository.

## Project Overview

A basic Python project demonstrating usage of the Anthropic API. It sends a simple message to Claude and prints the response.

## Project Structure

- `main.py` — Entry point; creates an Anthropic client and sends a "Hello, Claude!" message
- `setup_token.py` — Interactive helper to create a `.env` file with your `ANTHROPIC_API_KEY`
- `requirements.txt` — Python dependencies
- `.env` — Local API key file (not committed to version control)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your API key:
   ```bash
   python setup_token.py
   ```
   This creates a `.env` file with your `ANTHROPIC_API_KEY`.

3. Run the example:
   ```bash
   python main.py
   ```

## Environment

- Python 3.x
- Dependencies: `anthropic>=0.39.0`, `python-dotenv>=1.0.0`
- API key loaded from `.env` via `python-dotenv`

## Notes

- The `.env` file must exist with a valid `ANTHROPIC_API_KEY` before running `main.py`
- The model used is `claude-sonnet-4-20250514`
