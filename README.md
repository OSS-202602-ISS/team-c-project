# Student Expense Analyzer

> Reads student expense records from a CSV file, filters transactions exceeding budget limits, and reports category overspending summaries in the terminal and Excel.

**Team C** · `@NguyenQuocKhai0505`, `@vitendz196`, `@yugesh153`, `@pasang143-90` · Track: **A + B**

---

## 1. What this tool does

| Stage | What happens |
|---|---|
| Input | `data/expenses.csv`: 25 student expense records, each with an `amount` and a `budget_limit` |
| Process | `filter_over_budget()` in `src/process.py` keeps rows where `amount > budget_limit` and adds an `overspent` column. You can also filter by category and by a minimum overspent amount. `summarize_by_category()` adds up the overspending per category. |
| Output | Two Rich tables in the terminal, and an Excel report `over_budget.xlsx` with two sheets |

## 2. Run it

You need Python 3.12 or newer. The pinned `numpy==2.5.5` in `requirements.txt`
does not install on Python 3.11.

**Windows (lab PC): use a cmd terminal.**

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.main
```

### Command-line flags

| Flag | Default | What it does |
|---|---|---|
| `--input` | `data/expenses.csv` | Path to the input CSV file |
| `--category` | none (all categories) | Keep only this category, for example `Food`. Upper or lower case does not matter. |
| `--min-overspent` | `0` (no limit) | Keep only rows where `overspent` is at least this amount |
| `--output` | `over_budget.xlsx` | Path of the Excel report to write |

### Examples

```bash
# Default run: all over-budget rows from data/expenses.csv
python -m src.main

# Only Food rows that went over budget by 5000 or more
python -m src.main --category Food --min-overspent 5000

# Read another file and write the report somewhere else
python -m src.main --input data/expenses.csv --output custom_report.xlsx
```

## 3. Input format

A CSV file with a header row and these five columns:

| Column | Type | Example |
|---|---|---|
| `date` | text (YYYY-MM-DD) | `2026-11-02` |
| `category` | text | `Food` |
| `item` | text | `Coffee and cheesecake` |
| `amount` | number | `12500` |
| `budget_limit` | number | `8000` |

```csv
date,category,item,amount,budget_limit
2026-11-01,Food,Lunch at campus cafeteria,6500,8000
2026-11-02,Food,Coffee and cheesecake,12500,8000
```

- Rows with an empty cell are skipped.
- Rows where `amount` or `budget_limit` is not a number are skipped.
- If the file does not exist, is empty, or misses a required column, the tool
  prints a short error message and stops with exit code 1.

## 4. Output

**Terminal**

1. *Over-Budget Student Expenses*: every matching row with its `overspent`
   amount, largest first.
2. *Overspending Summary by Category*: `category`, `count` and
   `total_overspent`, largest total first.

If no row matches, the tool prints
`No over-budget expenses found matching the criteria!` and does not write a file.

**Excel file** (`over_budget.xlsx` by default)

| Sheet | Columns |
|---|---|
| `Over_Budget_Items` | `date`, `category`, `item`, `amount`, `budget_limit`, `overspent` |
| `Category_Summary` | `category`, `count`, `total_overspent` |

The `.xlsx` file is generated output, so `.gitignore` keeps it out of the repository.

## 5. Run the tests

```bash
python -m pytest
```

All tests in `tests/test_process.py` should pass. Manual test results are in
[`docs/manual-test-table.md`](docs/manual-test-table.md).

## 6. Project documents

| File | What is in it |
|---|---|
| [`docs/project-plan.md`](docs/project-plan.md) | Scope, libraries, roles and schedule |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How the team uses branches, commits and pull requests |
| [`THIRD_PARTY.md`](THIRD_PARTY.md) | Every library we use, its version and license |
| [`AI_USAGE.md`](AI_USAGE.md) | Log of how we used AI tools |
| [`docs/manual-test-table.md`](docs/manual-test-table.md) | Manual test cases and their results |

## 7. License

MIT. See [`LICENSE`](LICENSE).
