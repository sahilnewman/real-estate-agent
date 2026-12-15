
import joblib
import pandas as pd

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "saved_models"


def predict_price(city, year, flat_size=1200):

    city = city.strip()

    if not 2018 <= year <= 2040:
        raise ValueError("Year must be between 2018 and 2040")

    # Find city model without case sensitivity
    available_models = {
        path.stem.lower(): path
        for path in MODEL_DIR.glob("*.pkl")
    }

    model_path = available_models.get(city.lower())

    if model_path is None:
        available = list(available_models.keys())
        raise FileNotFoundError(
            f"Model not found for {city}. Available: {available}"
        )

    # Load trained model
    model = joblib.load(model_path)

    # Create future date
    future = pd.DataFrame({
        "ds": [pd.Timestamp(year=year, month=1, day=1)]
    })

    # Predict price per square foot
    forecast = model.predict(future)

    if forecast.empty or "yhat" not in forecast.columns:
        raise ValueError("Invalid model prediction")

    sqft_price = float(forecast["yhat"].iloc[0])

    if not pd.notna(sqft_price) or sqft_price <= 0:
        raise ValueError("Invalid predicted price")

    total_price = sqft_price * flat_size

    return {
        "price_per_sqft": round(sqft_price, 2),
        "flat_size_sqft": flat_size,
        "estimated_price": round(total_price)
    }
