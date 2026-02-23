"""Tests for datopy core functions."""

import pandas as pd
import pytest

import datopy


def test_list_datasets_returns_list():
    result = datopy.list_datasets()
    assert isinstance(result, list)
    assert len(result) == 10


def test_list_datasets_sorted():
    result = datopy.list_datasets()
    assert result == sorted(result)


def test_load_dataset_returns_dataframe():
    for name in datopy.list_datasets():
        df = datopy.load_dataset(name)
        assert isinstance(df, pd.DataFrame), f"{name} did not return a DataFrame"
        assert len(df) > 0, f"{name} is empty"


def test_load_dataset_invalid_name():
    with pytest.raises(ValueError, match="not found"):
        datopy.load_dataset("nonexistent_dataset")


def test_describe_dataset_returns_dict():
    for name in datopy.list_datasets():
        info = datopy.describe_dataset(name)
        assert isinstance(info, dict)
        assert "name" in info
        assert "description" in info
        assert "source" in info
        assert "columns" in info
        assert "rows" in info
        assert "filename" not in info  # filename should be excluded


def test_describe_dataset_invalid_name():
    with pytest.raises(ValueError, match="not found"):
        datopy.describe_dataset("nonexistent_dataset")


def test_search_datasets_by_name():
    results = datopy.search_datasets("population")
    assert len(results) >= 2
    assert "population_by_department_2022" in results


def test_search_datasets_by_category():
    results = datopy.search_datasets("economy")
    assert "gdp_annual" in results
    assert "inflation_annual" in results
    assert "poverty_rate" in results


def test_search_datasets_case_insensitive():
    results_lower = datopy.search_datasets("population")
    results_upper = datopy.search_datasets("POPULATION")
    assert results_lower == results_upper


def test_search_datasets_no_match():
    results = datopy.search_datasets("zzz_nonexistent_zzz")
    assert results == []


def test_load_dataset_columns_match_metadata():
    for name in datopy.list_datasets():
        df = datopy.load_dataset(name)
        info = datopy.describe_dataset(name)
        assert list(df.columns) == info["columns"], (
            f"{name}: columns mismatch. Got {list(df.columns)}, expected {info['columns']}"
        )


def test_load_dataset_row_count_matches_metadata():
    for name in datopy.list_datasets():
        df = datopy.load_dataset(name)
        info = datopy.describe_dataset(name)
        assert len(df) == info["rows"], (
            f"{name}: row count mismatch. Got {len(df)}, expected {info['rows']}"
        )


def test_version():
    assert hasattr(datopy, "__version__")
    assert datopy.__version__ == "0.1.0"
