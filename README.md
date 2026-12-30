# Python scripts

A couple of small scripts for my teacher to look at.

## What's here

- `guessing_game.py` — pick a number between 1 and 20, six tries per round, with a running win count.
- `sales_analysis.py` — reads a CSV with `date,category,amount`, prints summary stats, totals by category, and month-to-month change, then writes `report.txt`.
- `sales.csv` — sample data, created automatically if the file is missing.
- `report.txt` — output from the last run of `sales_analysis.py`.

## Running

```bash
python guessing_game.py
python sales_analysis.py
python sales_analysis.py --category Software
python sales_analysis.py --file other_sales.csv
```
