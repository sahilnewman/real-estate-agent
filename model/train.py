
import pandas as pd
import joblib

from pathlib import Path
from prophet import Prophet

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "prices.csv"
MODEL_DIR = BASE_DIR / "saved_models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

def train_models():

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset missing: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE)

    required_columns = ["city", "year", "avg_price_sqft"]

    if not all(col in df.columns for col in required_columns):
        raise ValueError("Dataset columns are incorrect")

    df = df.dropna(subset=required_columns)

    for city in df["city"].unique():

        print(f"Training model for {city}")

        city_df = df[df["city"] == city].copy()

        prophet_df = city_df.rename(
            columns={
                "year": "ds",
                "avg_price_sqft": "y"
            }
        )[["ds", "y"]]

        prophet_df["ds"] = pd.to_datetime(
            prophet_df["ds"].astype(int).astype(str),
            format="%Y"
        )

        prophet_df["y"] = pd.to_numeric(
            prophet_df["y"],
            errors="raise"
        )

        prophet_df = prophet_df.sort_values("ds")

        if len(prophet_df) < 2:
            print(f"Skipping {city}: insufficient data")
            continue

        model = Prophet(
            yearly_seasonality=False,
            weekly_seasonality=False,
            daily_seasonality=False
        )

        model.fit(prophet_df)

        model_file = MODEL_DIR / f"{city}.pkl"

        joblib.dump(model, model_file)

        print(f"Saved: {model_file}")

    print("All city models trained successfully!")


if __name__ == "__main__":
    train_models()
