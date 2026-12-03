# Student Expense Analyzer

> Reads student expense records from a CSV file, filters transactions exceeding budget limits, and reports category overspending summaries in the terminal and Excel.

**Team C** · `@NguyenQuocKhai0505`, `@vitendz196`, `@yugesh153`, `@pasang143-90` · Track: **A + B**

---

## 1. What this tool does

| Stage | In this template | In our project |
|---|---|---|
| Input | `data/sample_input.csv` + `config.yaml` | `data/expenses.csv` (25 student expense records with `amount` and `budget_limit`) |
| Process | `src/process.py` (two functions) | `filter_over_budget()` & `summarize_by_category()` — filters overspent rows (`amount > budget_limit`) and aggregates totals by category |
| Output | table in the terminal, optional Excel file | Rich formatted terminal tables + multi-sheet Excel report (`over_budget.xlsx`) |

## 2. Run it

**Windows (lab PC): use a cmd terminal.**

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.main