from __future__ import annotations

import argparse
import json
from pathlib import Path

from .composer import ProjectInput, compose_report


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a form-ready AI Agent achievement report."
    )
    parser.add_argument("input", help="Path to project JSON input file")
    parser.add_argument(
        "--output",
        "-o",
        default="report.md",
        help="Output Markdown report path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    data = json.loads(input_path.read_text(encoding="utf-8"))
    project = ProjectInput.from_dict(data)
    report = compose_report(project)

    output_path.write_text(report, encoding="utf-8")
    print(f"Report written to {output_path}")


if __name__ == "__main__":
    main()
