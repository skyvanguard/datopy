"""Basic usage examples for datopy."""

import datopy

# List all available datasets
print("Available datasets:")
for name in datopy.list_datasets():
    print(f"  - {name}")

print()

# Load a dataset
df = datopy.load_dataset("population_by_department_2022")
print("Population by department (2022 Census):")
print(df.head())
print(f"\nTotal population: {df['total'].sum():,}")

print()

# Describe a dataset
info = datopy.describe_dataset("gdp_annual")
print(f"Dataset: {info['name']}")
print(f"Description: {info['description']}")
print(f"Source: {info['source']}")
print(f"Period: {info['period']}")
print(f"Columns: {info['columns']}")

print()

# Search datasets by keyword
print("Datasets related to 'economy':")
for name in datopy.search_datasets("economy"):
    print(f"  - {name}")

print()

# Compare 2012 vs 2022 census
pop_2012 = datopy.load_dataset("population_by_department_2012")
pop_2022 = datopy.load_dataset("population_by_department_2022")
print(f"Total population 2012: {pop_2012['total'].sum():,}")
print(f"Total population 2022: {pop_2022['total'].sum():,}")
print(f"Growth: {pop_2022['total'].sum() - pop_2012['total'].sum():,}")
