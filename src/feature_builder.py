import pandas as pd
import numpy as np


def build_features(df: pd.DataFrame):
    """
    Create engineered features from user inputs.
    """

    # Premium course
    df["PremiumCourse"] = (df["price"] > 100).astype(int)

    # Lecture density
    df["LectureDensity"] = (
        df["num_lectures"] /
        df["content_duration"].replace(0, np.nan)
    )

    # Discount percentage
    if "PurchaseAmount" in df.columns:
        df["DiscountPercent"] = (
            df["Discount"] /
            df["PurchaseAmount"].replace(0, np.nan)
        ) * 100
    else:
        df["DiscountPercent"] = (
            df["Discount"] /
            df["price"].replace(0, np.nan)
        ) * 100

    # Price band
    df["PriceBand"] = pd.cut(
        df["price"],
        bins=[-1, 50, 150, np.inf],
        labels=["Low", "Medium", "High"]
    )

    # Duration bucket
    df["DurationBucket"] = pd.cut(
        df["content_duration"],
        bins=[0, 5, 20, np.inf],
        labels=["Short", "Medium", "Long"]
    )

    # Experience bucket
    df["ExperienceBucket"] = pd.cut(
        df["YearsOfExperience"],
        bins=[0, 5, 10, np.inf],
        labels=["Beginner", "Intermediate", "Expert"]
    )

    # Rating tier
    if "TeacherRating" in df.columns:
        df["RatingTier"] = pd.cut(
            df["TeacherRating"],
            bins=[0, 4.0, 4.5, 5.1],
            labels=["Average", "Good", "Excellent"]
        )

        df["TeacherExperienceScore"] = (
            df["TeacherRating"] *
            df["YearsOfExperience"]
        )

    # Replace infinities
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    # Fill numeric columns
    numeric_cols = df.select_dtypes(include=["number"]).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)

    # Fill categorical columns
    categorical_cols = df.select_dtypes(
        include=["object", "category", "string"]
    ).columns

    for col in categorical_cols:
        if df[col].isnull().any():
            mode = df[col].mode()
            if not mode.empty:
                df[col] = df[col].fillna(mode.iloc[0])

    return df