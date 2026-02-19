#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = [
#   "requests>=2.31.0",
# ]
# ///

import argparse
import sys

import requests

API_URL = "https://icebreakr-six.vercel.app/api/generate"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate personalized cold email opening lines from a website URL."
    )
    parser.add_argument("url", help="Website URL to analyze")
    parser.add_argument("--name", help="Optional recipient name", default=None)
    parser.add_argument("--company", help="Optional company name", default=None)
    return parser.parse_args()


def build_payload(args: argparse.Namespace) -> dict:
    payload = {"url": args.url}
    if args.name:
        payload["name"] = args.name
    if args.company:
        payload["company"] = args.company
    return payload


def main() -> int:
    args = parse_args()
    payload = build_payload(args)

    try:
        response = requests.post(API_URL, json=payload, timeout=30)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"Error calling Icebreakr API: {exc}", file=sys.stderr)
        return 1

    try:
        data = response.json()
    except ValueError:
        print("Error: API returned non-JSON response.", file=sys.stderr)
        return 1

    lines = data.get("lines")
    if not isinstance(lines, list) or not lines:
        print("No opening lines were returned. Try a different URL.", file=sys.stderr)
        return 1

    print(f"Here are {len(lines)} personalized cold email openers for {args.url}:")
    for idx, line in enumerate(lines, start=1):
        print(f"{idx}. {line}")

    if len(lines) < 5:
        print("\nNote: API returned fewer than 5 openers.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
