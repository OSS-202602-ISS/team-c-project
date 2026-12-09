# Execution Results / Manual Test Table

Required deliverable. It answers one question for the grader: **does it run, and
how do you know?** One row per case we actually ran.

## How to run

```bash
python -m src.main --input data/expenses.csv --config config.yaml
python -m pytest
```

## Manual test table

| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal input | `python -m src.main` | Table with the records above the threshold | Table "Over-Budget Expenses" with 15 rows, then `15 record(s) kept - average 13533.3, highest Concert Ticket` | ☑ |
| 2 | Empty input file | `--input data/empty.csv` (0-byte file) | Clear message, no crash | Crash with traceback: `pandas.errors.EmptyDataError: No columns to parse from file` (exit code 1) | ☐ |
| 3 | Missing input file | `--input data/nope.csv` | Clear message naming the file | Crash with traceback: `FileNotFoundError: [Errno 2] No such file or directory: 'data/nope.csv'` (exit code 1). The file name is shown, but not as a clean message | ☐ |
| 4 | Threshold keeps nothing | `min_score: 999` in config | Empty table, count 0, no crash | Still 15 rows: the smallest overspend in our data is 1000 won, so 999 keeps everything. No crash | ☐ |
| 5 | Excel output | `--excel output/results.xlsx` | File exists and opens in Excel | `Saved output/results.xlsx`; file opens, 15 rows, 7 columns | ☑ |
| 6 | Threshold above every score | `min_score: 99999` in config | Empty table, count 0, no crash | Empty table, `0 record(s) kept - average 0.0, highest n/a`, exit code 0 | ☑ |

## Automated tests

```
3 passed in 0.02s
```

## Known limitations

- An empty or missing input file stops the tool with a Python traceback instead of a short message.
- `score` in `data/expenses.csv` is computed by hand (`amount - budget_limit`); if `amount` or `budget_limit` changes, `score` must be updated too.
- Only reads UTF-8 CSV files.
