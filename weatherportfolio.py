import streamlit as st
import requests

api_key = st.secrets["OPENWEATHER_API_KEY"]
st.write("Key length:", len(api_key), "| Starts with:", api_key[:3])

URL = "https://api.openweathermap.org/data/2.5/weather"


st.title("Weather Prediction App")
st.write("Enter a city name to get its weather information.")


city_name = st.text_input("Enter a city name").strip()
if st.button("Search weather"):
    if not city_name:
        st.warning("Please enter a city name first.")
    else:
        params = {
            "q": city_name,
            "appid": api_key,
            "units": "metric"
        }

        response = requests.get(URL, params=params)

        if response.status_code == 200:
            data = response.json()
            st.write("Raw API response:", data)

            city = data['name']
            country = data['sys']['country']
            temperature = data['main']['temp']
            weather_description = data['weather'][0]['description']

            st.write(f"City: {city}, Country: {country}")
            st.write(f"Temperature: {temperature}°C")
            st.write(f"Weather Description: {weather_description}")

        else:
            body = response.json()
            st.error(f"❌ Error: Could not retrieve weather data for '{city_name}'. Check your spelling! {body}")
