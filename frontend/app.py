import streamlit as st
import requests
import re

st.title(
    "🏠 Property Price AI Agent"
)

query = st.text_input(
    "Ask your question"
)

if st.button("Estimate"):

    city_match = re.search(
        r"(Hyderabad|Pune|Bangalore)",
        query,
        re.I
    )

    year_match = re.search(
        r"(20\d{2})",
        query
    )

    if city_match and year_match:

        city = city_match.group(0)

        year = int(
            year_match.group(0)
        )

        response = requests.get(
            f"http://PUBLIC_IP:8000/predict?city={city}&year={year}"
        )

        data = response.json()

        st.success(
            f"Estimated Property Price: ₹{data['estimated_price']:,}"
        )