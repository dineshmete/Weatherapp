import streamlit as st
import requests
import os
from dotenv import load_dotenv  # ✅ to load .env file

# Load environment variables
load_dotenv()

# Get API key from .env
api_key = os.getenv("API_KEY")

st.set_page_config(page_title="🌦 Maharashtra Weather App", layout="centered")

# Title
st.markdown("<h1 style='text-align: center; color: #1E90FF;'>🌤 Maharashtra Weather App</h1>", unsafe_allow_html=True)

# List of cities
maharashtra_cities = [
    "Mumbai", "Pune", "Nagpur", "Thane", "Nashik",
    "Aurangabad", "Solapur", "Kolhapur", "Amravati", "Satara","Latur"
]

city = st.selectbox("🏙 Select City from Maharashtra:", maharashtra_cities)

if st.button("🔍 Get Weather"):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        condition = data["weather"][0]["main"].lower()
        description = data["weather"][0]["description"].capitalize()
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        # Weather icons
        if "rain" in condition:
            img_url = "https://cdn-icons-png.flaticon.com/512/1163/1163624.png"
        elif "cloud" in condition:
            img_url = "https://cdn-icons-png.flaticon.com/512/1163/1163621.png"
        elif "clear" in condition:
            img_url = "https://cdn-icons-png.flaticon.com/512/869/869869.png"
        elif "storm" in condition or "thunder" in condition:
            img_url = "https://cdn-icons-png.flaticon.com/512/1146/1146860.png"
        else:
            img_url = "https://cdn-icons-png.flaticon.com/512/1163/1163661.png"

        col1, col2 = st.columns([2,1])
        with col1:
            st.success(f"📍 Weather in {data['name']}, {data['sys']['country']}")
            st.metric("🌡 Temperature", f"{temp}°C", f"Feels {feels_like}°C")
            st.metric("💧 Humidity", f"{humidity}%")
            st.metric("🌬 Wind Speed", f"{wind_speed} m/s")
            st.write(f"**Condition:** {description}")

        with col2:
            st.image(img_url, width=150)
    else:
        st.error("⚠ Could not fetch weather data. Try again!")
