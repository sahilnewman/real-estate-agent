import pandas as pd
from prophet import Prophet
import joblib
import os

df = pd.read_csv("data/prices.csv")

cities = df["city"].unique()

os.makedirs("saved_models", exist_ok=True)

for city in cities:

    city_df = df[df["city"] == city]

    prophet_df = city_df.rename(
        columns={
            "year": "ds",
            "avg_price_sqft": "y"
        }
    )

    prophet_df["ds"] = pd.to_datetime(
        prophet_df["ds"],
        format="%Y"
    )

    model = Prophet()

    model.fit(prophet_df)

    joblib.dump(
        model,
        f"saved_models/{city}.pkl"
    )

print("done")