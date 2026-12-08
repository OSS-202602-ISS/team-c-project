import argparse
import sys

import pandas as pd
from rich.console import Console
from rich.table import Table
from src.process import filter_over_budget, summarize_by_category


def render_table(console: Console, df: pd.DataFrame, title: str) -> None:
    """Render a pandas DataFrame as a formatted Rich table in the terminal."""
    table = Table(title=title, show_header=True, header_style="bold magenta")
    for col in df.columns:
        table.add_column(str(col), style="cyan")

    for _, row in df.iterrows():
        table.add_row(*[str(val) for val in row])

    console.print(table)


def main() -> None:
    parser = argparse.ArgumentParser(description="Student Expense Analyzer CLI")
    parser.add_argument("--input", default="data/expenses.csv", help="Path to input CSV file")
    parser.add_argument("--category", default=None, help="Filter by expense category (e.g., Food)")
    parser.add_argument("--min-overspent", type=float, default=0, help="Minimum overspent amount")
    parser.add_argument("--output", default="over_budget.xlsx", help="Output Excel file path")
    args = parser.parse_args()

    console = Console()
    try:
        over_budget_df = filter_over_budget(
            csv_path=args.input,
            category=args.category,
            min_overspent=args.min_overspent,
        )
    except FileNotFoundError:
        console.print(f"[bold red]Error:[/bold red] input file not found: {args.input}")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        console.print(f"[bold red]Error:[/bold red] input file is empty: {args.input}")
        sys.exit(1)
    except ValueError as err:
        console.print(f"[bold red]Error:[/bold red] {args.input}: {err}")
        sys.exit(1)

    if over_budget_df.empty:
        console.print("[green]No over-budget expenses found matching the criteria![/green]")
        return

    summary_df = summarize_by_category(over_budget_df)

    # Display both detailed and summary tables in the terminal
    render_table(console, over_budget_df, "Over-Budget Student Expenses")
    render_table(console, summary_df, "Overspending Summary by Category")

    # Export both tables to separate sheets in an Excel workbook
    with pd.ExcelWriter(args.output, engine="openpyxl") as writer:
        over_budget_df.to_excel(writer, sheet_name="Over_Budget_Items", index=False)
        summary_df.to_excel(writer, sheet_name="Category_Summary", index=False)

    console.print(f"[bold green]Successfully exported report to {args.output}[/bold green]")


if __name__ == "__main__":
    main()