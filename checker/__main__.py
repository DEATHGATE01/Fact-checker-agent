"""Command-line entry point for the groundedness checker."""

import argparse
from collections import Counter
from pathlib import Path

from . import check_groundedness


def _read_text(path: Path, parser: argparse.ArgumentParser) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        parser.error(f"could not read {path} ({error})")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="python -m checker",
        description="Check an answer against a reference document.",
    )
    parser.add_argument("--reference", type=Path, required=True, help="UTF-8 reference file")
    parser.add_argument("--answer", type=Path, required=True, help="UTF-8 answer file")
    args = parser.parse_args()

    reference = _read_text(args.reference, parser)
    answer = _read_text(args.answer, parser)
    results = check_groundedness(reference, answer)

    for result in results:
        evidence = result["evidence"] or "(none)"
        print(f"[{result['verdict']}] {result['claim']}")
        print(f"  Evidence  {evidence}")
        print(f"  Overlap   {result['score']:.2%}")

    counts = Counter(result["verdict"] for result in results)
    summary = ", ".join(
        f"{counts[verdict]} {verdict}"
        for verdict in ("supported", "partial", "unsupported", "contradicted")
    )
    print(f"Summary  {summary}")


if __name__ == "__main__":
    main()
