from src.process import filter_over_budget, summarize_by_category


def test_filter_over_budget_default(tmp_path):
    sample_csv = tmp_path / "expenses.csv"
    sample_csv.write_text(
        "date,category,item,amount,budget_limit\n"
        "2026-11-01,Food,Lunch,6500,8000\n"
        "2026-11-02,Food,Coffee,12500,8000\n"
        "2026-11-03,Shopping,Jacket,45000,30000\n",
        encoding="utf-8",
    )
    result = filter_over_budget(str(sample_csv))
    assert len(result) == 2
    assert result.iloc[0]["item"] == "Jacket"
    assert result.iloc[0]["overspent"] == 15000


def test_filter_over_budget_with_criteria(tmp_path):
    sample_csv = tmp_path / "expenses.csv"
    sample_csv.write_text(
        "date,category,item,amount,budget_limit\n"
        "2026-11-02,Food,Coffee,12500,8000\n"
        "2026-11-03,Food,Dinner,22000,15000\n"
        "2026-11-04,Shopping,Jacket,45000,30000\n",
        encoding="utf-8",
    )
    filtered = filter_over_budget(str(sample_csv), category="Food", min_overspent=5000)
    assert len(filtered) == 1
    assert filtered.iloc[0]["item"] == "Dinner"


def test_summarize_by_category(tmp_path):
    sample_csv = tmp_path / "expenses.csv"
    sample_csv.write_text(
        "date,category,item,amount,budget_limit\n"
        "2026-11-02,Food,Coffee,12500,8000\n"
        "2026-11-03,Shopping,Jacket,45000,30000\n",
        encoding="utf-8",
    )
    over_df = filter_over_budget(str(sample_csv))
    summary = summarize_by_category(over_df)
    assert len(summary) == 2
    assert summary["total_overspent"].sum() == 19500