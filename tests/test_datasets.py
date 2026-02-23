"""Tests for dataset files and metadata integrity."""

from pathlib import Path

from datopy.datasets import DATASETS

DATA_DIR = Path(__file__).parent.parent / "datopy" / "data"


def test_all_csv_files_exist():
    for name, meta in DATASETS.items():
        filepath = DATA_DIR / meta["filename"]
        assert filepath.exists(), f"CSV file missing for dataset '{name}': {filepath}"


def test_all_datasets_have_required_keys():
    required_keys = {
        "name",
        "description",
        "source",
        "source_url",
        "period",
        "category",
        "columns",
        "rows",
        "filename",
    }
    for name, meta in DATASETS.items():
        missing = required_keys - set(meta.keys())
        assert not missing, f"Dataset '{name}' missing keys: {missing}"


def test_dataset_names_match_keys():
    for key, meta in DATASETS.items():
        assert key == meta["name"], (
            f"Key '{key}' does not match name '{meta['name']}'"
        )


def test_csv_filenames_end_with_csv():
    for name, meta in DATASETS.items():
        assert meta["filename"].endswith(".csv"), (
            f"Dataset '{name}' filename does not end with .csv"
        )


def test_categories_are_valid():
    valid_categories = {
        "population", "crime", "economy", "geography", "trade", "education", "safety",
    }
    for name, meta in DATASETS.items():
        assert meta["category"] in valid_categories, (
            f"Dataset '{name}' has invalid category '{meta['category']}'"
        )
