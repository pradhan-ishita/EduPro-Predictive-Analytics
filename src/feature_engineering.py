import pandas as pd
import numpy as np
from pathlib import Path

# ----------------------------------
# Paths
# ----------------------------------
PROCESSED = Path("data/processed")

# ----------------------------------
# Load merged dataset
# ----------------------------------
df = pd.read_csv(PROCESSED / "merged_dataset.csv")

# ----------------------------------
# Price Band
# ----------------------------------
df["PriceBand"] = pd.cut(
    df["price"],
    bins=[-1, 50, 150, 500],
    labels=["Low", "Medium", "High"]
)

# ----------------------------------
# Duration Bucket
# ----------------------------------
df["DurationBucket"] = pd.cut(
    df["content_duration"],
    bins=[0, 5, 20, 100],
    labels=["Short", "Medium", "Long"]
)

# ----------------------------------
# Experience Bucket
# ----------------------------------
df["ExperienceBucket"] = pd.cut(
    df["YearsOfExperience"],
    bins=[0, 5, 10, 20],
    labels=["Beginner", "Intermediate", "Expert"]
)

# ----------------------------------
# Rating Tier
# ----------------------------------
df["RatingTier"] = pd.cut(
    df["TeacherRating"],
    bins=[0, 4.0, 4.5, 5.1],
    labels=["Average", "Good", "Excellent"]
)

# ----------------------------------
# Convert Published Date
# ----------------------------------
df["published_timestamp"] = pd.to_datetime(
    df["published_timestamp"],
    utc=True
).dt.tz_localize(None)

today = pd.Timestamp.now()

df["CourseAgeDays"] = (
    today - df["published_timestamp"]
).dt.days

# ----------------------------------
# Safe Division Features
# ----------------------------------

df["RevenuePerEnrollment"] = (
    df["Revenue"] /
    df["Enrollments"].replace(0, np.nan)
)

df["ReviewRatio"] = (
    df["num_reviews"] /
    df["num_subscribers"].replace(0, np.nan)
)

df["RevenuePerSubscriber"] = (
    df["Revenue"] /
    df["num_subscribers"].replace(0, np.nan)
)

df["LectureDensity"] = (
    df["num_lectures"] /
    df["content_duration"].replace(0, np.nan)
)

df["DiscountPercent"] = (
    df["Discount"] /
    df["PurchaseAmount"].replace(0, np.nan)
) * 100

# ----------------------------------
# Premium Course
# ----------------------------------
df["PremiumCourse"] = (
    df["price"] > 100
).astype(int)

# ----------------------------------
# Teacher Experience Score
# ----------------------------------
df["TeacherExperienceScore"] = (
    df["YearsOfExperience"] *
    df["TeacherRating"]
)

# ----------------------------------
# Subject Popularity
# ----------------------------------
subject_popularity = (
    df.groupby("subject")["Enrollments"]
      .mean()
)

df["SubjectPopularity"] = (
    df["subject"]
      .map(subject_popularity)
)

# ----------------------------------
# Clean Infinite & Missing Values
# ----------------------------------
# Replace infinity values with NaN
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Fill numeric columns with 0
numeric_cols = df.select_dtypes(include=["number"]).columns
df[numeric_cols] = df[numeric_cols].fillna(0)

# Fill categorical columns with their mode
categorical_cols = df.select_dtypes(include=["category", "object", "string"]).columns

for col in categorical_cols:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

# ----------------------------------
# Save Dataset
# ----------------------------------
output_path = PROCESSED / "featured_dataset.csv"

df.to_csv(output_path, index=False)

# ----------------------------------
# Display Summary
# ----------------------------------
print("=" * 60)
print("FEATURE ENGINEERING COMPLETED")
print("=" * 60)

print(f"\nFinal Shape : {df.shape}")

print("\nNew Columns Added:")
new_columns = [
    "PriceBand",
    "DurationBucket",
    "ExperienceBucket",
    "RatingTier",
    "CourseAgeDays",
    "RevenuePerEnrollment",
    "ReviewRatio",
    "RevenuePerSubscriber",
    "LectureDensity",
    "DiscountPercent",
    "PremiumCourse",
    "TeacherExperienceScore",
    "SubjectPopularity"
]

for col in new_columns:
    print(f"✓ {col}")

print("\nDataset saved to:")
print(output_path)

print("\nFirst 5 Rows:")
print(df.head())