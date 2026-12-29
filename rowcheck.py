from pathlib import Path
import argparse
import json
import sys

import csv


def check(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        try:
            header = next(rows, [])
            if not header:
                yield "Missing header"
                return
            seen = set()
            for column, key in enumerate(header, 1):
                key = key.strip().casefold()
                if not key:
                    yield f"Blank header at column {column}"
                elif key in seen:
                    yield f"Duplicate header at column {column}"
                seen.add(key)
            for number, row in enumerate(rows, 2):
                if len(row) != len(header):
                    yield f"Record {number} has {len(row)} fields, expected {len(header)}"
        except csv.Error as exc:
            raise ValueError(f"Line {rows.line_num} - {exc}") from exc


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description='Check comma-separated CSV files for blank or repeated column names and inconsistent record widths. Header comparisons ignore case and outer whitespace. Record numbers include the header.')
    cli.add_argument("file", type=Path)
    cli.add_argument("--json", action="store_true", help="Print a JSON list")
    args = cli.parse_args()
    try:
        findings = list(check(args.file))
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    if args.json:
        print(json.dumps(findings, ensure_ascii=True))
    else:
        for finding in findings:
            print(finding)
        print(f"{len(findings)} finding(s)")
    sys.exit(int(bool(findings)))
