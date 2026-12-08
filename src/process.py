import pandas as pd

REQUIRED_COLUMNS = ["date", "category", "item", "amount", "budget_limit"]


def filter_over_budget(
    csv_path: str = "data/expenses.csv",
    category: str | None = None,
    min_overspent: float = 0,
) -> pd.DataFrame:
    """Read expenses CSV and filter over-budget rows by optional criteria."""
    df = pd.read_csv(csv_path)

    # Stop early with a clear message instead of a KeyError further down
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(missing)}")

    df = df.dropna()
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df["budget_limit"] = pd.to_numeric(df["budget_limit"], errors="coerce")
    df = df.dropna(subset=["amount", "budget_limit"])

    # 1. Core criterion: keep rows where spending exceeds the budget limit
    over_budget = df[df["amount"] > df["budget_limit"]].copy()
    over_budget["overspent"] = over_budget["amount"] - over_budget["budget_limit"]

    # 2. Optional filter by expense category (e.g., "Food", "Shopping")
    if category:
        over_budget = over_budget[
            over_budget["category"].str.lower() == category.strip().lower()
        ]

    # 3. Optional filter by minimum overspent threshold
    if min_overspent > 0:
        over_budget = over_budget[over_budget["overspent"] >= min_overspent]

    # 4. Sort descending by overspent amount so largest overruns appear first
    return over_budget.sort_values(by="overspent", ascending=False).reset_index(drop=True)


def summarize_by_category(over_budget_df: pd.DataFrame) -> pd.DataFrame:
    """Group over-budget expenses by category and calculate totals."""
    if over_budget_df.empty:
        return pd.DataFrame(columns=["category", "count", "total_overspent"])

    summary = (
        over_budget_df.groupby("category", as_index=False)
        .agg(count=("item", "count"), total_overspent=("overspent", "sum"))
        .sort_values(by="total_overspent", ascending=False)
        .reset_index(drop=True)
    )
    return summary