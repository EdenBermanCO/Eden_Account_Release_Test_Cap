"""Generate a sample CSV file and write it to /results."""

import csv
from pathlib import Path


RESULTS_DIR = Path("/results")

HEADERS = ["id", "name", "age", "city"]
ROWS = [
    [1, "Alice", 30, "New York"],
    [2, "Bob", 25, "Los Angeles"],
    [3, "Carol", 35, "Chicago"],
    [4, "Dave", 28, "Houston"],
    [5, "Eve", 22, "Phoenix"],
]


def generate_csv(output_path: Path) -> None:
    """Write sample data to a CSV file at the given path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADERS)
        writer.writerows(ROWS)
    print(f"CSV written to: {output_path}")


def main() -> None:
    output_path = RESULTS_DIR / "output.csv"
    generate_csv(output_path)


if __name__ == "__main__":
    main()
