import pandas as pd
import pytest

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


def test_filter_over_budget_empty_file_raises(tmp_path):
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("", encoding="utf-8")
    with pytest.raises(pd.errors.EmptyDataError):
        filter_over_budget(str(empty_csv))


def test_filter_over_budget_header_only_returns_empty(tmp_path):
    header_csv = tmp_path / "header_only.csv"
    header_csv.write_text("date,category,item,amount,budget_limit\n", encoding="utf-8")
    result = filter_over_budget(str(header_csv))
    assert result.empty


def test_filter_over_budget_missing_column_raises(tmp_path):
    sample_csv = tmp_path / "expenses.csv"
    sample_csv.write_text(
        "date,category,item,amount\n"
        "2026-11-01,Food,Lunch,9000\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="budget_limit"):
        filter_over_budget(str(sample_csv))


def test_filter_over_budget_skips_non_numeric_amount(tmp_path):
    sample_csv = tmp_path / "expenses.csv"
    sample_csv.write_text(
        "date,category,item,amount,budget_limit\n"
        "2026-11-01,Food,Lunch,abc,8000\n"
        "2026-11-02,Food,Dinner,12000,8000\n",
        encoding="utf-8",
    )
    result = filter_over_budget(str(sample_csv))
    assert len(result) == 1
    assert result.iloc[0]["item"] == "Dinner"
    assert result.iloc[0]["overspent"] == 4000


def test_filter_over_budget_unknown_category_returns_empty(tmp_path):
    sample_csv = tmp_path / "expenses.csv"
    sample_csv.write_text(
        "date,category,item,amount,budget_limit\n"
        "2026-11-02,Food,Coffee,12500,8000\n",
        encoding="utf-8",
    )
    result = filter_over_budget(str(sample_csv), category="NonExistent")
    assert result.empty


def test_summarize_by_category_empty_dataframe():
    summary = summarize_by_category(pd.DataFrame())
    assert summary.empty
    assert list(summary.columns) == ["category", "count", "total_overspent"]
