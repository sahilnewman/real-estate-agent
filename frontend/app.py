
import streamlit as st
import requests
import re

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Real Estate AI Agent",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Real Estate Price Forecasting Agent")

st.write(
    "Estimate future property prices using machine learning."
)

query = st.text_input(
    "Ask your question",
    placeholder="I want to buy a 2 BHK flat in Hyderabad in 2029"
)

if st.button("Estimate Property Price"):

    city_match = re.search(
        r"\b(Hyderabad|Pune|Bangalore)\b",
        query,
        re.I
    )

    year_match = re.search(
        r"\b(20\d{2})\b",
        query
    )

    if not city_match or not year_match:

        st.error(
            "Currently supported cities: Hyderabad, Pune and Bangalore. "
            "Please enter a valid year."
        )

    else:

        city = city_match.group(0)
        year = int(year_match.group(0))

        try:

            with st.spinner("Calculating property price..."):

                response = requests.get(
                    f"{API_URL}/predict",
                    params={
                        "city": city,
                        "year": year
                    },
                    timeout=60
                )

            if response.status_code == 200:

                data = response.json()

                st.success("Prediction generated successfully!")

                st.subheader("Property Price Forecast")

                st.write("City:", data["city"])

                st.write("Forecast Year:", data["year"])

                st.write(
                    "Price per sq.ft:",
                    f"₹{data['price_per_sqft']:,.2f}"
                )

                st.write(
                    "Flat Size:",
                    f"{data['flat_size_sqft']:,} sq.ft"
                )

                st.metric(
                    "Estimated Property Price",
                    f"₹{data['estimated_price']:,}"
                )

            else:

                try:
                    error = response.json().get(
                        "detail",
                        response.text
                    )
                except ValueError:
                    error = response.text

                st.error(f"API Error: {error}")

        except requests.exceptions.ConnectionError:

            st.error("Cannot connect to the Real Estate API.")

        except requests.exceptions.Timeout:

            st.error("Prediction request timed out.")

        except requests.exceptions.RequestException as e:

            st.error(f"Request failed: {e}")
