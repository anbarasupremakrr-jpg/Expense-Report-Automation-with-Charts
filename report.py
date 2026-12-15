"""Expense Report Automation with Charts.

Usage:
    python report.py data/expenses_sample.csv
    python report.py my_file.csv --out output

Reads a CSV (date, category, amount, note), skips bad rows, prints totals by
month / category / top 3 expenses per month, saves a Markdown report and charts.
"""
import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # no window needed, just save PNGs
import matplotlib.pyplot as plt
import pandas as pd

REQUIRED = ["date", "category", "amount", "note"]


def load_expenses(path):
    """Return (clean_df, skipped_count, total_rows)."""
    df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        sys.exit(f"Error: CSV is missing column(s): {', '.join(missing)}")

    total_rows = len(df)
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")  # 'abc'/empty -> NaN
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["category"] = df["category"].astype(str).str.strip()

    good = df["amount"].notna() & (df["amount"] >= 0) & df["date"].notna()
    clean = df[good].copy()
    clean["month"] = clean["date"].dt.strftime("%Y-%m")
    return clean, total_rows - len(clean), total_rows


def summarise(df):
    by_month = df.groupby("month")["amount"].sum().round(2)
    by_cat = df.groupby("category")["amount"].sum().round(2).sort_values(ascending=False)
    top3 = {
        m: g.sort_values("amount", ascending=False).head(3)
        for m, g in df.groupby("month")
    }
    return by_month, by_cat, top3


def make_charts(by_month, by_cat, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)

    ax = by_month.plot(kind="bar", color="#4C78A8", figsize=(7, 4), rot=0)
    ax.set_title("Total expenses by month")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (Rs)")
    for p in ax.patches:
        ax.annotate(f"{p.get_height():,.0f}", (p.get_x() + p.get_width() / 2, p.get_height()),
                    ha="center", va="bottom", fontsize=8)
    plt.tight_layout()
    plt.savefig(out_dir / "by_month.png", dpi=150)
    plt.close()

    ax = by_cat.sort_values().plot(kind="barh", color="#F58518", figsize=(7, 4))
    ax.set_title("Total expenses by category")
    ax.set_xlabel("Amount (Rs)")
    ax.set_ylabel("")
    plt.tight_layout()
    plt.savefig(out_dir / "by_category.png", dpi=150)
    plt.close()

    plt.figure(figsize=(6, 6))
    plt.pie(by_cat, labels=by_cat.index, autopct="%1.1f%%", startangle=90)
    plt.title("Share of spending by category")
    plt.tight_layout()
    plt.savefig(out_dir / "category_share.png", dpi=150)
    plt.close()


def write_markdown(by_month, by_cat, top3, used, skipped, total, out_dir):
    L = ["# Expense report", "",
         f"- Rows in file: {total}", f"- Rows used: {used}", f"- Rows skipped: {skipped}", "",
         "## Total by month", "", "| Month | Total |", "|---|---|"]
    L += [f"| {m} | {v:,.2f} |" for m, v in by_month.items()]
    L += ["", "## Total by category", "", "| Category | Total |", "|---|---|"]
    L += [f"| {c} | {v:,.2f} |" for c, v in by_cat.items()]
    L += ["", "## The 3 largest expenses each month", ""]
    for m, g in top3.items():
        items = "; ".join(f"{r.date:%Y-%m-%d} {r.category} {r.amount:,.2f} ({r.note})"
                          for r in g.itertuples())
        L.append(f"- {m}: {items}")
    L += ["", "## Charts", "", "![By month](by_month.png)", "",
          "![By category](by_category.png)", "", "![Category share](category_share.png)", ""]
    (out_dir / "report.md").write_text("\n".join(L), encoding="utf-8")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Expense report with charts")
    ap.add_argument("csv_file", help="CSV with columns: date,category,amount,note")
    ap.add_argument("--out", default="output", help="output folder (default: output)")
    args = ap.parse_args()

    path = Path(args.csv_file)
    if not path.exists():
        sys.exit(f"Error: file not found: {path}")

    df, skipped, total = load_expenses(path)
    if df.empty:
        sys.exit("Error: no valid rows found in the file.")

    by_month, by_cat, top3 = summarise(df)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    make_charts(by_month, by_cat, out_dir)
    print(write_markdown(by_month, by_cat, top3, len(df), skipped, total, out_dir))
    print(f"\nSaved report + charts in: {out_dir.resolve()}")


if __name__ == "__main__":
    main()
