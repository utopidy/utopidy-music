import argparse
from pathlib import Path
from typing import Sequence

from utopidy_music.notation.musicxml_writer import write_test_score


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="utopidy-music",
        description="Transform audio into playable notation.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    test_score_parser = subparsers.add_parser(
        "test-score",
        help="Generate a minimal test MusicXML score.",
    )
    test_score_parser.add_argument(
        "output",
        type=Path,
        help="Path for the generated MusicXML file.",
    )

    return parser


def main(argv: Sequence[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "test-score":
        write_test_score(args.output)
        print(f"Wrote MusicXML score to {args.output}")
