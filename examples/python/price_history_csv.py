"""Save a card's price history at one grade as a CSV file.

    python price_history_csv.py pi_4561 "PSA 9" > charizard_psa9.csv
"""
import csv
import sys

import pokeinvest


def main():
    card = sys.argv[1] if len(sys.argv) > 1 else "pi_4561"
    grade = sys.argv[2] if len(sys.argv) > 2 else "PSA 9"
    history = pokeinvest.price_history(card, grade)
    points = history.get("grades", {}).get(grade, [])
    if not points:
        sys.exit(f"No price history for {card} at {grade}")
    out = csv.writer(sys.stdout, lineterminator="\n")
    columns = list(points[0].keys())
    out.writerow(columns)
    for point in points:
        out.writerow([point.get(c) for c in columns])


if __name__ == "__main__":
    try:
        main()
    except pokeinvest.ApiError as e:
        sys.exit(str(e))
