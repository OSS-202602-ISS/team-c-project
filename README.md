# Student Expense Analyzer

> Reads student expense records from a CSV file and reports which expenses went over their budget, in the terminal and optionally in Excel.

**Team C** · `@NguyenQuocKhai0505`, `@vitendz196`, `@yugesh153`, `@pasang143-90` · Track: **A**

---

## 1. What this tool does

| Stage | In this template | In our project |
|---|---|---|
| Input | `data/sample_input.csv` + `config.yaml` | `data/expenses.csv` (25 student expenses) + `config.yaml` |
| Process | `src/process.py` (two functions) | `filter_records()` keeps the expenses whose `score` (`amount - budget_limit`) is at least `min_score`; `summarize()` gives the count, the largest overspend and the average |
| Output | table in the terminal, optional Excel file | table "Over-Budget Expenses" + one summary line, optional `.xlsx` file |

## 2. Run it

You need Python 3.12 or newer: the pinned `numpy==2.5.5` in `requirements.txt`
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

The same run with every option:

```bash
python -m src.main --input data/expenses.csv --config config.yaml --excel output/results.xlsx
```

### Example output

```
            Over-Budget Expenses
+-------------------------------------------+
| Name                              | Score |
|-----------------------------------+-------|
| Coffee and cheesecake             |  4500 |
| Winter padded jacket              | 39000 |
| Fried chicken dinner with friends |  9000 |
| Mobile data plan                  |  3000 |
| Cinema ticket and popcorn         |  4000 |
| Wireless mouse                    |  3000 |
| Late night taxi home              |  8500 |
| Concert ticket                    | 65000 |
| Korean BBQ buffet                 | 12000 |
| Running shoes                     | 25000 |
| Intercity bus to Seoul            |  1000 |
| Sushi set dinner                  |  6000 |
| Dental checkup co-pay             | 15000 |
| Data science reference book       |  7000 |
| Ramen and gyoza                   |  1000 |
+-------------------------------------------+
15 record(s) kept - average 13533.3, highest Concert Ticket
```

`Score` is how many won the expense went over its budget. With `min_score: 1`
in `config.yaml`, only expenses that went over budget are shown.

## 3. Input format

`data/expenses.csv` has a header row and these columns:

| Column | Example | Used by the tool |
|---|---|---|
| `date` | `2026-11-02` | no (kept for the Excel file) |
| `category` | `Food` | no (kept for the Excel file) |
| `item` | `Coffee and cheesecake` | no |
| `amount` | `12500` | no |
| `budget_limit` | `8000` | no |
| `name` | `Coffee and cheesecake` | yes - shown in the table |
| `score` | `4500` (= `amount - budget_limit`) | yes - compared with `min_score` |

`config.yaml`:

```yaml
title: "Over-Budget Expenses"   # heading printed above the table
min_score: 1                    # expenses with a smaller score are dropped
```

## 4. Run the tests

```bash
python -m pytest
```

Expected: `3 passed`. Manual test results are in
[`docs/manual-test-table.md`](docs/manual-test-table.md).

## 5. Project documents

| File | What is in it |
|---|---|
| [`docs/project-plan.md`](docs/project-plan.md) | Scope, libraries, roles and schedule |
| [`docs/manual-test-table.md`](docs/manual-test-table.md) | What we ran and what happened |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How the team uses branches, commits and pull requests |
| [`THIRD_PARTY.md`](THIRD_PARTY.md) | Every library we use, its version and license |
| [`AI_USAGE.md`](AI_USAGE.md) | Log of how we used AI tools |

## 6. License

MIT. See [`LICENSE`](LICENSE).
