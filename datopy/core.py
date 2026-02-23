"""Core functions for loading and querying Paraguay datasets."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .datasets import DATASETS

_DATA_DIR = Path(__file__).parent / "data"


def load_dataset(name: str) -> pd.DataFrame:
    """Load a dataset by name and return a pandas DataFrame.

    Parameters
    ----------
    name : str
        Name of the dataset to load. Use ``list_datasets()`` to see available names.

    Returns
    -------
    pd.DataFrame
        The dataset as a pandas DataFrame.

    Raises
    ------
    ValueError
        If the dataset name is not found.
    """
    if name not in DATASETS:
        available = ", ".join(sorted(DATASETS))
        raise ValueError(
            f"Dataset '{name}' not found. Available datasets: {available}"
        )

    filepath = _DATA_DIR / DATASETS[name]["filename"]
    return pd.read_csv(filepath)


def list_datasets() -> list[str]:
    """Return a sorted list of available dataset names.

    Returns
    -------
    list[str]
        Sorted list of dataset names.
    """
    return sorted(DATASETS.keys())


def describe_dataset(name: str) -> dict:
    """Return metadata for a dataset.

    Parameters
    ----------
    name : str
        Name of the dataset.

    Returns
    -------
    dict
        Dictionary with keys: name, description, source, source_url,
        period, category, columns, rows.

    Raises
    ------
    ValueError
        If the dataset name is not found.
    """
    if name not in DATASETS:
        available = ", ".join(sorted(DATASETS))
        raise ValueError(
            f"Dataset '{name}' not found. Available datasets: {available}"
        )

    return {k: v for k, v in DATASETS[name].items() if k != "filename"}


def search_datasets(query: str) -> list[str]:
    """Search datasets by keyword in name, description, or category.

    Parameters
    ----------
    query : str
        Search term (case-insensitive).

    Returns
    -------
    list[str]
        Sorted list of matching dataset names.
    """
    query_lower = query.lower()
    results = []
    for name, meta in DATASETS.items():
        searchable = f"{name} {meta['description']} {meta['category']}".lower()
        if query_lower in searchable:
            results.append(name)
    return sorted(results)
