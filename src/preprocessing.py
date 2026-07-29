import pandas as pd
from pathlib import Path

RAW_DATA = Path("data/raw")
PROCESSED_DATA = Path("data/processed")

PROCESSED_DATA.mkdir(parents=True, exist_ok=True)

# Load datasets
courses = pd.read_csv(RAW_DATA / "Courses.csv")
teachers = pd.read_csv(RAW_DATA / "Teachers.csv")
transactions = pd.read_csv(RAW_DATA / "Transactions.csv")

# -----------------------------
# Merge Courses + Teachers
# -----------------------------
merged = pd.merge(
    courses,
    teachers,
    left_on="course_id",
    right_on="CourseID",
    how="inner"
)

# -----------------------------
# Merge with Transactions
# -----------------------------
merged = pd.merge(
    merged,
    transactions,
    on="CourseID",
    how="inner"
)

# -----------------------------
# Remove duplicate ID column
# -----------------------------
merged.drop(columns=["course_id"], inplace=True)

# -----------------------------
# Save merged dataset
# -----------------------------
merged.to_csv(PROCESSED_DATA / "merged_dataset.csv", index=False)

print("=" * 60)
print("Merged Dataset Created Successfully!")
print("=" * 60)

print("\nShape:")
print(merged.shape)

print("\nColumns:")
print(merged.columns.tolist())

print("\nFirst 5 Rows:")
print(merged.head())