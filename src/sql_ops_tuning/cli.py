from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .analyzer import analyze, parse_metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze SQL query metrics")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="tuning-report.json")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    recommendations = analyze(parse_metrics(payload))
    Path(args.output).write_text(json.dumps([asdict(item) for item in recommendations], indent=2), encoding="utf-8")
    print(f"Generated {len(recommendations)} recommendations")


if __name__ == "__main__":
    main()
