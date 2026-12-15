# Expense Report Automation with Charts

Python script that reads an expenses CSV, skips bad rows, and generates a report with totals and charts.

Built for the VirtualWorks Python Development internship (Task 5).

## Features
- Reads CSV with columns `date,category,amount,note`
- Skips bad rows (empty amount, non-numeric like `abc`, negative amount, invalid date)
- Total by month and by category
- 3 largest expenses each month
- Saves `report.md` + 3 charts (PNG): by month, by category, category share
- Works with any CSV in the same format

## Setup
Python 3.10+ required.

```bash
pip install -r requirements.txt
```

## Usage
```bash
python report.py data/expenses_sample.csv
python report.py data/my_expenses.csv --out my_output
```
Output goes to the `output/` folder by default.

## Project structure
```
report.py                 main script
requirements.txt          pandas, matplotlib
data/my_expenses.csv      my own sample data
data/expenses_sample.csv  provided test file (51 rows, 6 bad)
data/expected_results.md  expected numbers to verify the script
sample_output/            example report + charts
```

## Verification
Running on `data/expenses_sample.csv` gives 51 rows read, 45 used, 6 skipped, and every total matches `data/expected_results.md`.

## Sample charts
![By month](sample_output/by_month.png)
![By category](sample_output/by_category.png)
![Category share](sample_output/category_share.png)

## Tech
Python, pandas, matplotlib
