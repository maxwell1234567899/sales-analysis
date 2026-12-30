"""Sales data analyzer: a step up from a budget tracker into data analysis.

Reads a CSV with columns: date,category,amount
Prints summary statistics, a category breakdown, and a monthly trend,
then saves the whole report to report.txt.

New skills: csv.DictReader, statistics, defaultdict, lambdas, argparse,
file writing, and cleaning bad data before analyzing it.
"""

import argparse
import csv
import statistics
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# Used only if sales.csv doesn't exist yet, so the script runs right away.
SAMPLE_DATA = """date,category,amount
2026-01-05,Hardware,120.00
2026-01-09,Software,49.99
2026-01-14,Support,85.00
2026-01-22,Hardware,230.50
2026-01-28,Software,49.99
2026-02-03,Support,110.00
2026-02-11,Hardware,95.00
2026-02-17,Software,149.99
2026-02-23,Software,49.99
2026-03-02,Hardware,310.00
2026-03-08,Support,75.00
2026-03-15,Software,199.99
2026-03-19,Hardware,145.25
2026-03-27,Support,130.00
"""


def load_sales(path):
    """Turn CSV rows into (date, category, amount) tuples, skipping bad rows."""
    sales = []
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                date = datetime.strptime(row["date"], "%Y-%m-%d").date()
                category = row["category"].strip()
                amount = float(row["amount"])
            except (KeyError, ValueError, TypeError):
                continue  # ignore blank, incomplete, or non-numeric rows
            sales.append((date, category, amount))
    return sales


def overall_stats(sales):
    """Calculate the headline numbers for a list of sales."""
    amounts = [amount for _, _, amount in sales]
    return {
        "count": len(amounts),
        "total": sum(amounts),
        "mean": statistics.mean(amounts),
        "median": statistics.median(amounts),
        "min": min(amounts),
        "max": max(amounts),
    }


def group_totals(sales, key_func):
    """Sum amounts into a dictionary using key_func to pick each group's key."""
    totals = defaultdict(float)
    for date, category, amount in sales:
        totals[key_func(date, category)] += amount
    return dict(totals)


def format_report(sales):
    """Build the full text report as a list of lines."""
    stats = overall_stats(sales)
    by_category = group_totals(sales, lambda date, cat: cat)
    by_month = group_totals(sales, lambda date, cat: date.strftime("%Y-%m"))

    lines = [
        "=== SALES ANALYSIS REPORT ===",
        "",
        f"Valid rows:      {stats['count']}",
        f"Total revenue:   ${stats['total']:,.2f}",
        f"Average sale:    ${stats['mean']:,.2f}",
        f"Median sale:     ${stats['median']:,.2f}",
        f"Smallest sale:   ${stats['min']:,.2f}",
        f"Largest sale:    ${stats['max']:,.2f}",
        "",
        "--- By category (sorted high to low) ---",
    ]

    for category, total in sorted(by_category.items(), key=lambda item: -item[1]):
        share = total / stats["total"] * 100
        lines.append(f"{category:<15} ${total:>9,.2f}  {share:5.1f}%")

    lines += ["", "--- Monthly trend (change vs. previous month) ---"]
    previous = None
    for month in sorted(by_month):
        total = by_month[month]
        if previous is None:
            change = ""
        else:
            pct = (total - previous) / previous * 100 if previous else 0
            change = f"  ({pct:+.1f}%)"
        lines.append(f"{month}  ${total:>9,.2f}{change}")
        previous = total

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Analyze a sales CSV file.")
    parser.add_argument("--file", default="sales.csv", help="CSV file to read")
    parser.add_argument("--category", help="Only analyze one category (e.g. Hardware)")
    args = parser.parse_args()

    path = Path(args.file)
    if not path.exists():
        path.write_text(SAMPLE_DATA, encoding="utf-8")
        print(f"Created sample data at {path}")

    sales = load_sales(path)
    if args.category:
        sales = [row for row in sales if row[1].lower() == args.category.lower()]
    if not sales:
        print("No valid rows to analyze.")
        return

    report = format_report(sales)
    print(report)
    Path("report.txt").write_text(report + "\n", encoding="utf-8")
    print("\nSaved to report.txt")


if __name__ == "__main__":
    main()
