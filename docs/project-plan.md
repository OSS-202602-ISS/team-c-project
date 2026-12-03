# Project Plan

## 1. The tool

- **Name**: Student Expense Analyzer
- **One sentence**: A command-line tool for university students to read their monthly expense records from a CSV file, filter over-budget purchases, and display a summary table.
- **Category**: data processing
- **Track**: A only

## 2. Scope - input, one processing step, output

| | Our project |
|---|---|
| **Input** | `data/expenses.csv` (columns: `date`, `category`, `item`, `amount`, `budget_limit`) |
| **Processing step** | Keep rows where `amount > budget_limit` and calculate total overspending per category |
| **Output** | A formatted summary table on the terminal and `over_budget.xlsx` |

**Definition of done**: one run command, one input, one output result.
Anything beyond that is track B, not the baseline.

## 3. Open source we plan to use

| Library | Why we need it | On the whitelist? |
|---|---|---|
| pandas | reads `expenses.csv`, filters over-budget rows, and writes `over_budget.xlsx` | yes |
| rich | prints a formatted summary table to the terminal | yes |
| openpyxl | enables Excel `.xlsx` file export with pandas | yes |

## 4. Team and roles

| Role | Who |
|---|---|
| PM | @NguyenQuocKhai0505 |
| Developer | @vitendz196 |
| Documentation | @pasang143-90 |
| Reviewer | @yugesh153 |

## 5. Schedule

| Chapter | What we finish |
|---|---|
| 11 | Repository set up, plan written, 3 issues opened, first feature branch |
| 12 | Core feature works end to end (the two blanks are filled) |
| 13 | Peer review, error handling, documentation complete, tests pass |
| Final submission | Final tag, "My contribution" written, peer evaluation done |

## 6. Risks

| What could go wrong | What we will do about it |
|---|---|
| Input CSV file has missing values or non-numeric amounts | Drop rows with empty cells and validate numeric columns before filtering |
| Teammates edit the same file on different branches | Assign each member a separate file (`data/`, `src/process.py`, `src/main.py`, `README.md`) |