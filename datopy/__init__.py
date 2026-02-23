"""datopy - Open datasets from Paraguay for data analysis and research."""

from .core import describe_dataset, list_datasets, load_dataset, search_datasets
from .datasets import DATASETS

__version__ = "0.1.0"
__all__ = [
    "DATASETS",
    "describe_dataset",
    "list_datasets",
    "load_dataset",
    "search_datasets",
]
