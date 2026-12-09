import streamlit as st
import requests

api_key = st.secrets["OPENWEATHER_API_KEY"]


URL = "https://api.openweathermap.org/data/2.5/weather"


st.title("Weather Prediction App")
st.write("Enter a city name to get its weather information.")
st.write("Key length:", len(api_key), "| Starts with:", api_key[:3])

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
        headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                }

        response = requests.get(URL, params=params, headers=headers)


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
            # Temporarily mask the middle of the key so it's safe to read
            masked_url = response.request.url.replace(api_key, f"{api_key[:4]}...{api_key[-4:]}")
            st.write("Requested URL:", masked_url)
            st.write("Is alphanumeric only?:", api_key.isalnum())
            st.error(f"❌ Error: {body}")

            st.error(f"❌ Error: Could not retrieve weather data for '{city_name}'. Check your spelling! {body}")
