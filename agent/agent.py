from langchain.tools import tool

@tool
def estimate_property_price(
    city:str,
    year:int
):
    """
    Predict house price.
    """