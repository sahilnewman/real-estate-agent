from fastapi import FastAPI

from predict import predict_price

app = FastAPI()

@app.get("/predict")

def predict(city:str, year:int):

    price = predict_price(
        city,
        year
    )

    return {
        "city": city,
        "year": year,
        "estimated_price": price
    }