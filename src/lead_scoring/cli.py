import argparse
from pathlib import Path

from .batch import score_csv


def main() -> int:
    parser = argparse.ArgumentParser(description="Score CRM leads from a CSV file.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args()

    for result in score_csv(args.input):
        print(f"{result.email},{result.score},{result.priority},{result.recommended_action}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
