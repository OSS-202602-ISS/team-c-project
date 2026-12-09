# AI Usage Log

Required if your team used AI - and in this course you are expected to.
Using AI is allowed and encouraged; **hiding it, or submitting output you cannot
explain, is not**. Submitting AI output as-is results in a deduction.

Add one row per meaningful use. Keep it honest and short.

| Date | Who | Tool | What you asked for | What you did with the answer |
|---|---|---|---|---|
| 2026-12-03 | `@NguyenQuocKhai0505` | Gemini | "Structure `docs/project-plan.md` and generate 25 realistic student expense rows for `data/expenses.csv`" | Reviewed column schema (`date, category, item, amount, budget_limit`), verified over-budget ratios, and merged via PR |
| 2026-12-03 | `@vitendz196` | Gemini | "Implement pandas filtering by category and minimum overspent amount, plus category aggregation in `src/process.py`" | Reviewed numeric coercion and sorting logic line by line, tested locally via CLI, and merged via PR |
| 2026-12-03 | `@yugesh153` | Gemini | "Connect `argparse` CLI flags, `rich` terminal tables, and `openpyxl` multi-sheet Excel export in `src/main.py`" | Verified CLI flag behavior (`--category`, `--min-overspent`) and inspected generated `.xlsx` sheets locally |
| 2026-12-03 | `@pasang143-90` | Gemini | "Fix pytest `ImportError` to match updated `src.process` functions and format `README.md` / `THIRD_PARTY.md`" | Updated `tests/test_process.py` with `tmp_path` fixtures, verified `3 passed` via `python -m pytest`, and updated docs |
| 2026-12-09 | `@NguyenQuocKhai0505` | Claude Code | "Read the instructor's Update 3 and restore the template `filter_records` / `summarize` in `src/process.py`, add `name,score` to `data/expenses.csv`" | Copied the 3 template files, checked both functions line by line against the docstrings, ran `python -m pytest` (3 passed) and `python -m src.main` (15 over-budget items), opened a PR for review |

## The rule you are graded on

For every line in this repository, any team member should be able to answer:

1. What does this line do?
2. Why is it here instead of some other approach?
3. How did you check that it actually works?

If the answer to any of these is "the AI wrote it", that code is not finished yet.

## Good prompts to reuse

- "Explain this error message line by line: \<paste error\>"
- "I want to \<goal\>. Here is my code: \<paste\>. What is the smallest change
  that gets me there, and what does that change do?"
- "Review this function for edge cases I have not handled - do not rewrite it."