"""Trains the model and saves it to model.joblib. Run: python train.py"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBRegressor

from fields import CHOICES, COLUMNS, NUMBERS

HERE = Path(__file__).parent
METRICS = {"R2": "r2", "average error (USD)": "neg_mean_absolute_error"}


def load_data():
    data = pd.read_csv(HERE / "data" / "glassdoor_pay.csv", encoding="utf-8-sig")
    return data[COLUMNS], data["BasePay"]


def build_model():
    prepare = ColumnTransformer([
        ("numbers", SimpleImputer(strategy="median"), NUMBERS),
        ("choices", make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")), CHOICES),
    ])
    estimator = XGBRegressor(n_estimators=250, max_depth=2, learning_rate=0.05, subsample=0.8, random_state=42)
    return Pipeline([("prepare", prepare), ("model", estimator)])


def main():
    x, y = load_data()
    folds = KFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(build_model(), x, y, cv=folds, scoring=METRICS)
    for name in METRICS:
        print(f"{name}: {abs(scores[f'test_{name}'].mean()):.3f}")
    joblib.dump(build_model().fit(x, y), HERE / "model.joblib", compress=3)


if __name__ == "__main__":
    main()
