"""Check the tables in this folder and summarise what they contain.

python Data/explore_data.py          check the tables and write Data/SUMMARY.md
python Data/explore_data.py --check  check the tables and that SUMMARY.md is current

Uses only the Python standard library. It never changes a data file.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUMMARY = HERE / "SUMMARY.md"
# Published tables are rounded to the nearest million, so sums can differ slightly.
ROUNDING = 5

# Each table, the columns that identify a row, and its text columns.
TABLES = {
    "alberta_surplus_deficit.csv": (
        ["fiscal_year"], ["fiscal_status", "reporting_basis", "source_document"]),
    "ministry_expenses.csv": (
        ["fiscal_year", "ministry_normalized"], ["raw_ministries", "source"]),
    # A ministry can have a regular line and a COVID-19 line, so no key is unique.
    "ministry_expenses_detail.csv": (
        None, ["fiscal_year", "ministry_raw", "ministry_normalized", "source"]),
    "ministry_expenses_wide.csv": (["fiscal_year"], []),
    "fiscal_plan_2026_revenue.csv": (["Category", "Item"], []),
    "fiscal_plan_2026_ministry_expenses.csv": (["Ministry"], []),
    "fiscal_plan_2026_fiscal_summary.csv": (["Section", "Item"], []),
    "fiscal_plan_2026_financial_position.csv": (["Section", "Item"], []),
    "fiscal_plan_2026_long.csv": (["Table", "Category", "Item", "Fiscal Year"], []),
}
# The only column with blanks: pension provisions before 2008-09.
MAY_BE_BLANK = {("alberta_surplus_deficit.csv", "pension_provisions_millions")}


def load(name):
    with (HERE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def load_all():
    return {name: load(name) for name in TABLES}


def number(text):
    return float(text) if text else 0.0


def check_shape(tables):
    problems = []
    listed = {path.name for path in HERE.glob("*.csv")}
    problems += [f"{name}: not described in explore_data.py" for name in sorted(listed - set(TABLES))]
    for name, (key, text) in TABLES.items():
        rows = tables[name]
        keys = [tuple(row[column] for column in (key or row)) for row in rows]
        if len(keys) != len(set(keys)):
            problems.append(f"{name}: repeated rows")
        for line, row in enumerate(rows, 2):
            for column, value in row.items():
                if not value:
                    if (name, column) not in MAY_BE_BLANK:
                        problems.append(f"{name} line {line}: {column} is blank")
                elif column not in text and column not in (key or []):
                    try:
                        float(value)
                    except ValueError:
                        problems.append(f"{name} line {line}: {column} is not a number")
    return problems


def check_totals(tables):
    problems = []

    def compare(label, parts, total, tolerance=ROUNDING):
        if abs(sum(parts) - total) > tolerance:
            problems.append(f"{label}: parts add to {sum(parts):,.0f}, total is {total:,.0f}")

    for row in tables["alberta_surplus_deficit.csv"]:
        year = row["fiscal_year"]
        value = {column: number(text) for column, text in row.items() if column.endswith("_millions")}
        columns = list(value)
        compare(f"{year} revenue", [value[c] for c in columns[1:8]], value["total_revenue_millions"])
        compare(f"{year} expense", [value["program_expense_millions"], value["debt_servicing_millions"],
                                    value["pension_provisions_millions"]], value["total_expense_millions"])
        compare(f"{year} balance", [value["total_revenue_millions"], -value["total_expense_millions"]],
                value["surplus_deficit_millions"])

    grouped = {}
    for row in tables["ministry_expenses_detail.csv"]:
        key = row["fiscal_year"], row["ministry_normalized"]
        grouped[key] = grouped.get(key, 0) + number(row["operating_expense_millions"])
    long = {(row["fiscal_year"], row["ministry_normalized"]): number(row["operating_expense_millions"])
            for row in tables["ministry_expenses.csv"]}
    wide = {(row["fiscal_year"], column): number(value) for row in tables["ministry_expenses_wide.csv"]
            for column, value in row.items() if column not in ("fiscal_year", "total_operating")}
    if not grouped == long == wide:
        problems.append("ministry_expenses: the detail, grouped and wide tables disagree")
    for row in tables["ministry_expenses_wide.csv"]:
        parts = [number(v) for c, v in row.items() if c not in ("fiscal_year", "total_operating")]
        compare(f"{row['fiscal_year']} operating expense", parts, number(row["total_operating"]), 0)

    revenue = tables["fiscal_plan_2026_revenue.csv"]
    ministries = tables["fiscal_plan_2026_ministry_expenses.csv"]
    fiscal = {row["Item"]: row for row in tables["fiscal_plan_2026_fiscal_summary.csv"]}
    for year in list(revenue[0])[2:]:
        items = [number(row[year]) for row in revenue if "total" not in row["Item"].lower()]
        compare(f"Plan revenue, {year}", items, number(fiscal["Total revenue"][year]))
        compare(f"Plan ministries, {year}", [number(r[year]) for r in ministries[:-1]],
                number(ministries[-1][year]))
        compare(f"Plan balance, {year}", [number(fiscal["Total revenue"][year]),
                -number(fiscal["Total expense"][year])], number(fiscal["Surplus / (deficit)"][year]))

    position = {row["Item"]: row for row in tables["fiscal_plan_2026_financial_position.csv"]}
    for date in list(next(iter(position.values())))[2:]:
        compare(f"Plan net financial assets, {date}",
                [number(position["Total financial assets"][date]), -number(position["Total liabilities"][date])],
                number(position["Net financial assets / (debt)"][date]))

    expected = {}
    for label, name, item in (("Revenue", "revenue", "Item"), ("Ministry Expense", "ministry_expenses", "Ministry"),
                              ("Fiscal Summary", "fiscal_summary", "Item")):
        for row in tables[f"fiscal_plan_2026_{name}.csv"]:
            category = row.get("Category") or row.get("Section") or "Operating"
            for year in [column for column in row if column[:2] == "20"]:
                if row[item] != "Total program expense":
                    expected[label, category, row[item], year] = number(row[year])
    actual = {(r["Table"], r["Category"], r["Item"], r["Fiscal Year"]): number(r["Value ($ millions)"])
              for r in tables["fiscal_plan_2026_long.csv"]}
    if actual != expected:
        problems.append("fiscal_plan_2026_long.csv: does not match the three tables it combines")
    return problems


def summarise(tables):
    history = tables["alberta_surplus_deficit.csv"]
    wide = tables["ministry_expenses_wide.csv"]
    fiscal = {row["Item"]: row for row in tables["fiscal_plan_2026_fiscal_summary.csv"]}
    lines = [
        "# What the budget tables show",
        "",
        "Made by `python Data/explore_data.py`; do not edit by hand. Amounts are millions of Canadian dollars, "
        "not adjusted for prices or population. Read the cautions in [README.md](README.md) before comparing years.",
        "",
        "## Size of each table",
        "",
        "| File | Rows | Columns | Blank cells |",
        "|---|---:|---:|---:|",
    ]
    for name, rows in tables.items():
        blanks = sum(not value for row in rows for value in row.values())
        lines.append(f"| {name} | {len(rows)} | {len(rows[0])} | {blanks} |")

    lines += ["", f"## Province-wide history, {history[0]['fiscal_year']} to {history[-1]['fiscal_year']}", "",
              "| Measure | Lowest | Highest | Latest year |", "|---|---:|---:|---:|"]
    for column, title in (("total_revenue_millions", "Total revenue"), ("resource_revenue_millions", "Resource revenue"),
                          ("total_expense_millions", "Total expense"), ("debt_servicing_millions", "Debt servicing"),
                          ("surplus_deficit_millions", "Surplus or deficit (-)")):
        low = min(history, key=lambda row: number(row[column]))
        high = max(history, key=lambda row: number(row[column]))
        lines.append(f"| {title} | {number(low[column]):,.0f} ({low['fiscal_year']}) | "
                     f"{number(high[column]):,.0f} ({high['fiscal_year']}) | {number(history[-1][column]):,.0f} |")
    deficits = sum(number(row["surplus_deficit_millions"]) < 0 for row in history)
    lines += ["", f"{deficits} of the {len(history)} years ended in a deficit."]

    first, last = wide[0], wide[-1]
    lines += ["", f"## Operating expense by group, {first['fiscal_year']} to {last['fiscal_year']}", "",
              f"| Group | {first['fiscal_year']} (forecast) | {last['fiscal_year']} (actual) | "
              f"Share in {last['fiscal_year']} | Largest one-year change |", "|---|---:|---:|---:|---|"]
    for column in list(first)[1:]:
        changes = [((number(new[column]) / number(old[column]) - 1) * 100, new["fiscal_year"])
                   for old, new in zip(wide, wide[1:])]
        change, year = max(changes, key=lambda pair: abs(pair[0]))
        share = number(last[column]) / number(last["total_operating"]) * 100
        title = "Total" if column == "total_operating" else column
        lines.append(f"| {title} | {number(first[column]):,.0f} | {number(last[column]):,.0f} | {share:.1f}% | "
                     f"{change:+.1f}% in {year} |")

    lines += ["", "The jump in 2015-16 is partly a change in how the government reported spending, "
              "not new spending. See caution 1 in [README.md](README.md#cautions)."]

    years = list(fiscal["Total revenue"])[2:]
    lines += ["", "## Fiscal Plan 2026-29", "", "| Measure | " + " | ".join(years) + " |",
              "|---|" + "---:|" * len(years)]
    for item in ("Total revenue", "Total expense", "Surplus / (deficit)", "Total capital plan",
                 "Total taxpayer-supported debt (capital + fiscal plan)"):
        lines.append(f"| {item} | " + " | ".join(f"{number(fiscal[item][year]):,.0f}" for year in years) + " |")
    return "\n".join(lines) + "\n"


def main():
    if sys.argv[1:] not in ([], ["--check"]):
        print(__doc__)
        return 2
    tables = load_all()
    problems = check_shape(tables)
    problems += check_totals(tables)
    if problems:
        print("\n".join(problems))
        return 1
    text = summarise(tables)
    if sys.argv[1:] == ["--check"]:
        if not SUMMARY.exists() or SUMMARY.read_text(encoding="utf-8") != text:
            print("Data/SUMMARY.md is out of date. Run: python Data/explore_data.py")
            return 1
    else:
        SUMMARY.write_text(text, encoding="utf-8", newline="\n")
    print(f"All {len(tables)} tables passed the checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
