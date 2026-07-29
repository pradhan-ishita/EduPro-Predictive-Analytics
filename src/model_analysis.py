import pandas as pd
import numpy as np
import joblib
from pathlib import Path
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ---------------------------------
# Paths
# ---------------------------------
PROCESSED = Path("data/processed")
MODELS = Path("models")
FIGURES = Path("reports/figures")

FIGURES.mkdir(parents=True, exist_ok=True)

# ---------------------------------
# Load Data
# ---------------------------------
df = pd.read_csv(PROCESSED / "featured_dataset.csv")
drop_columns = [
    # IDs
    "TransactionID",
    "CourseID",
    "TeacherID",

    # Text / URLs
    "url",
    "course_title",
    "published_timestamp",

    # Target
    "Revenue",

    # Target leakage features
    "RevenuePerEnrollment",
    "RevenuePerSubscriber"
]


X = df.drop(columns=drop_columns)
y = df["Revenue"]

# ---------------------------------
# Train-Test Split
# ---------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ---------------------------------
# Load Best Model
# ---------------------------------
model = joblib.load(MODELS / "best_model.pkl")

predictions = model.predict(X_test)

# ---------------------------------
# Metrics
# ---------------------------------
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))
r2 = r2_score(y_test, predictions)

print("=" * 50)
print("MODEL EVALUATION")
print("=" * 50)
print(f"MAE : {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R²  : {r2:.4f}")

# ---------------------------------
# Actual vs Predicted
# ---------------------------------
plt.figure(figsize=(7,7))
plt.scatter(y_test, predictions, alpha=0.6)
plt.xlabel("Actual Revenue")
plt.ylabel("Predicted Revenue")
plt.title("Actual vs Predicted Revenue")

min_val = min(y_test.min(), predictions.min())
max_val = max(y_test.max(), predictions.max())

plt.plot([min_val, max_val], [min_val, max_val])

plt.tight_layout()
plt.savefig(FIGURES / "actual_vs_predicted.png")
plt.close()

# ---------------------------------
# Residual Plot
# ---------------------------------
residuals = y_test - predictions

plt.figure(figsize=(7,5))
plt.scatter(predictions, residuals, alpha=0.6)
plt.axhline(0)
plt.xlabel("Predicted Revenue")
plt.ylabel("Residual")
plt.title("Residual Plot")

plt.tight_layout()
plt.savefig(FIGURES / "residual_plot.png")
plt.close()

# ---------------------------------
# Feature Importance
# ---------------------------------
regressor = model.named_steps["model"]

if hasattr(regressor, "feature_importances_"):

    feature_names = model.named_steps[
        "preprocessor"
    ].get_feature_names_out()

    importance = regressor.feature_importances_

    feature_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importance
    })

    feature_df = feature_df.sort_values(
        by="Importance",
        ascending=False
    ).head(15)

    plt.figure(figsize=(10,6))
    plt.barh(
        feature_df["Feature"],
        feature_df["Importance"]
    )

    plt.gca().invert_yaxis()
    plt.title("Top 15 Important Features")

    plt.tight_layout()
    plt.savefig(FIGURES / "feature_importance.png")
    plt.close()

    print("\nFeature importance plot saved.")

else:
    print("\nFeature importance not available for this model.")

print("\nAll plots saved in reports/figures/")