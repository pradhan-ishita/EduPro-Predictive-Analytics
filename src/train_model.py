

import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from feature_builder import build_features

PROCESSED = Path("data/processed")
MODELS = Path("models")
MODELS.mkdir(exist_ok=True)

df = pd.read_csv(PROCESSED / "featured_dataset.csv")

BASE_FEATURES = [
    "is_paid","price","num_subscribers","num_reviews","num_lectures",
    "level","content_duration","subject","Expertise",
    "YearsOfExperience","TeacherRating","Discount","Enrollments"
]

X = build_features(df[BASE_FEATURES].copy())
y = df["Revenue"]

categorical_cols = X.select_dtypes(include=["object","category","string","bool"]).columns
numeric_cols = X.select_dtypes(include=["number"]).columns

preprocessor = ColumnTransformer([
    ("num", Pipeline([("imputer", SimpleImputer(strategy="median"))]), numeric_cols),
    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_cols)
])

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

models={
    "Linear Regression":LinearRegression(),
    "Ridge Regression":Ridge(alpha=1.0),
    "Lasso Regression":Lasso(alpha=0.1,max_iter=10000),
    "Random Forest":RandomForestRegressor(n_estimators=200,random_state=42,n_jobs=-1),
    "Gradient Boosting":GradientBoostingRegressor(random_state=42)
}

best_pipeline=None
best_name=""
best_r2=-1e9
results=[]

for name,estimator in models.items():
    pipe=Pipeline([
        ("preprocessor",preprocessor),
        ("model",estimator)
    ])
    pipe.fit(X_train,y_train)
    pred=pipe.predict(X_test)
    mae=mean_absolute_error(y_test,pred)
    rmse=np.sqrt(mean_squared_error(y_test,pred))
    r2=r2_score(y_test,pred)
    results.append([name,mae,rmse,r2])
    if r2>best_r2:
        best_r2=r2
        best_name=name
        best_pipeline=pipe

print(pd.DataFrame(results,columns=["Model","MAE","RMSE","R2"]).sort_values("R2",ascending=False))
print("Best Model:",best_name)

joblib.dump(best_pipeline, MODELS/"best_model.pkl")
print("Saved:", MODELS/"best_model.pkl")
