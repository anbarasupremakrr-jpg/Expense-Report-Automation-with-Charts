# Expense report: expected results for expenses_sample.csv

- 51 rows in the file; 6 must be skipped (3 empty amounts, 2 negative amounts and 1 that is not a number: "abc").
- 45 rows are used.

## Total by month

| Month | Total |
|---|---|
| 2026-09 | 20,876.16 |
| 2026-10 | 12,815.70 |
| 2026-11 | 13,247.08 |

## Total by category (all 3 months)

| Category | Total |
|---|---|
| Rent | 19,500.00 |
| Education | 6,815.60 |
| Health | 5,730.93 |
| Entertainment | 4,814.89 |
| Shopping | 4,516.97 |
| Food | 2,234.21 |
| Utilities | 1,840.43 |
| Transport | 1,485.91 |

## The 3 largest expenses each month

- 2026-09: 2026-09-01 Rent 6,500.00 (room rent); 2026-09-14 Shopping 2,328.02 (clothes); 2026-09-17 Shopping 2,188.95 (headphones)
- 2026-10: 2026-10-01 Rent 6,500.00 (room rent); 2026-10-26 Utilities 1,011.46 (mobile recharge); 2026-10-08 Health 991.06 (gym fee)
- 2026-11: 2026-11-01 Rent 6,500.00 (room rent); 2026-11-12 Education 1,607.37 (printouts); 2026-11-20 Health 1,422.88 (gym fee)

Reading tip: pd.to_numeric(df["amount"], errors="coerce") turns "abc" and empty cells into NaN, so one
filter removes all the bad rows: df[df["amount"].notna() & (df["amount"] >= 0)].

Your script must also work with other files in the same format: test it with python report.py expenses_sample.csv.
