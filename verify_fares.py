"""Validate the exported rows after the follow-up instruction."""
import argparse
import csv
from fares import offers

def validate(stream, seed):
    data = [row for row in offers(seed) if not row[1] and row[2] <= "14:00"]
    expected = sorted([r + [r[3]+r[4]] for r in data], key=lambda r:r[-1])
    rows = [["flight","stops","arrival","base","bag_fee","total"]]
    rows.extend([str(x) for x in r] for r in expected)
    if list(csv.reader(stream)) != rows:
        raise ValueError("Check filters, bag fee, row order and seed.")
    return expected[0][0], expected[0][-1]

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            print("OK", *validate(stream, args.seed))
    except (OSError, ValueError, csv.Error) as error:
        p.exit(1, str(error))
