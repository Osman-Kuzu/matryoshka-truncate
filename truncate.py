import argparse
import csv
import math


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as file:
        return [[float(value) for value in row] for row in csv.reader(file) if row]


def truncate(rows, dimensions):
    if dimensions < 1:
        raise ValueError("dimensions must be positive")
    result = []
    for row in rows:
        if len(row) < dimensions:
            raise ValueError("row is shorter than dimensions")
        result.append(row[:dimensions])
    return result


def norm(row):
    return math.sqrt(sum(value * value for value in row))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("--dimensions", type=int, required=True)
    args = parser.parse_args()
    rows = truncate(read_rows(args.source), args.dimensions)
    print(f"dimensions: {args.dimensions} rows: {len(rows)}")
    for index, row in enumerate(rows, 1):
        print(f"row {index} norm: {norm(row):.2f}")


if __name__ == "__main__":
    main()
