import argparse
import sys

from dotenv import load_dotenv

from clinic_assistant.llm import call_llm
from clinic_assistant.extract import process_response


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="AI-powered clinic phone assistant. "
        "Analyzes phone call transcripts and outputs structured JSON."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--text",
        type=str,
        help="Transcript text to analyze (inline).",
    )
    group.add_argument(
        "--file",
        type=str,
        help="Path to a .txt file containing the transcript.",
    )

    args = parser.parse_args()

    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                transcript = f.read().strip()
        except FileNotFoundError:
            print(f"Error: file not found: {args.file}", file=sys.stderr)
            sys.exit(1)
    else:
        transcript = args.text

    if not transcript:
        print("Error: transcript is empty.", file=sys.stderr)
        sys.exit(1)

    try:
        raw = call_llm(transcript)
        output = process_response(raw)
        print(output)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)