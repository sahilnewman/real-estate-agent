import joblib
import pandas as pd

def predict_price(city, year):

    model = joblib.load(
        f"saved_models/{city}.pkl"
    )

    future = pd.DataFrame({
        "ds": [
            pd.to_datetime(
                str(year)
            )
        ]
    })

    forecast = model.predict(
        future
    )

    sqft_price = forecast["yhat"].iloc[0]

    flat_size = 1200

    total_price = sqft_price * flat_size

    return round(total_price)