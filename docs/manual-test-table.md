# Manual Test Table

Manual test cases executed to verify the CLI behavior, filtering criteria, Excel export, and automated test suite of **Student Expense Analyzer (`team-c-project`)**.

| Test ID | Feature / Scenario | Command Run | Expected Result | Actual Result | Tester | Date | Status |
|---|---|---|---|---|---|---|---|
| MT-01 | Default CLI run on sample CSV | `python -m src.main` | Reads `data/expenses.csv`, prints 15 over-budget rows and category summary tables in Rich format, and exports `over_budget.xlsx`. | Displayed both formatted Rich tables in terminal and created `over_budget.xlsx` with `Over_Budget_Items` and `Category_Summary` sheets. | `@yugesh153` | 2026-12-03 | PASS |
| MT-02 | Filter by category and minimum overspent | `python -m src.main --category Food --min-overspent 5000` | Displays only `Food` transactions with `overspent >= 5000` (3 items) and updates category summary. | Printed 3 matching `Food` items (*Korean BBQ buffet*, *Fried chicken dinner*, *Sushi set dinner*) and updated Excel export. | `@vitendz196` | 2026-12-03 | PASS |
| MT-03 | Empty filter result handling | `python -m src.main --category NonExistent` | Exits cleanly without traceback and prints a message indicating no matching records. | Printed green status message: `No over-budget expenses found matching the criteria!` | `@yugesh153` | 2026-12-03 | PASS |
| MT-04 | Custom output file path | `python -m src.main --output custom_report.xlsx` | Saves the multi-sheet Excel report to `custom_report.xlsx`. | Created `custom_report.xlsx` in project root with valid formatting and columns. | `@NguyenQuocKhai0505` | 2026-12-03 | PASS |
| MT-05 | Automated unit tests | `python -m pytest` | All 3 unit tests in `tests/test_process.py` pass without errors. | Terminal output: `3 passed in 0.67s`. | `@pasang143-90` | 2026-12-03 | PASS |
| MT-06 | Input file does not exist | `python -m src.main --input data/nope.csv` | Prints a clear error, no traceback, exit code 1. | Printed `Error: input file not found: data/nope.csv`; exit code 1. | `@NguyenQuocKhai0505` (run with Claude Code) | 2026-12-08 | PASS |
| MT-07 | Input CSV missing a required column | `python -m src.main --input <file>` where the file header is `date,category,item,amount` | Prints which column is missing, no traceback, exit code 1. | Printed `Error: <file>: Missing required column(s): budget_limit`; exit code 1. | `@NguyenQuocKhai0505` (run with Claude Code) | 2026-12-08 | PASS |
| MT-08 | Input CSV is an empty (0-byte) file | `python -m src.main --input <empty file>` | Prints a clear error, no traceback, exit code 1. | Printed `Error: input file is empty: <file>`; exit code 1. | `@NguyenQuocKhai0505` (run with Claude Code) | 2026-12-08 | PASS |
| MT-09 | Automated unit tests after adding edge-case tests | `python -m pytest` | All 9 unit tests in `tests/test_process.py` pass. | Terminal output: `9 passed`. | `@NguyenQuocKhai0505` (run with Claude Code) | 2026-12-08 | PASS |
