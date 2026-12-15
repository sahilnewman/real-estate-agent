
from fastapi import FastAPI, HTTPException, Query
from predict import predict_price
import logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Real Estate Price Forecasting API",
    description="AI-powered property price forecasting",
    version="1.0"
)


@app.get("/")
def home():

    return {
        "status": "success",
        "message": "Real Estate Agent API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/predict")
def predict(
    city: str = Query(...),
    year: int = Query(...),
    flat_size: int = Query(1200, gt=0)
):

    try:

        result = predict_price(
            city,
            year,
            flat_size
        )

        return {
            "status": "success",
            "city": city,
            "year": year,
            "currency": "INR",
            **result
        }

    except FileNotFoundError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:

        logger.exception("Prediction failed")

        raise HTTPException(
            status_code=500,
            detail="Internal prediction error. Check backend logs."
        )
