import sys
import requests
from .helpers import get_api_key

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city: str, units: str = "metric") -> dict:
    """Fetch weather using free OpenWeather 2.5 API (India supported)."""
    api_key = get_api_key()

    # Force lookups for Indian cities
    city_query = f"{city},IN"
    params = {"q": city_query, "appid": api_key, "units": units}

    try:
        res = requests.get(API_URL, params=params, timeout=10)
        res.raise_for_status()
        data = res.json()

        return {
            "name": data["name"],
            "main": data["weather"][0]["main"],
            "description": data["weather"][0]["description"],
            "temp": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "humidity": data["main"]["humidity"],
        }

    except requests.exceptions.HTTPError:
        # API returns valid body with error details
        try:
            msg = res.json().get("message", "Unknown error")
        except Exception:
            msg = "Invalid API response"
        raise Exception(msg)

    except requests.exceptions.RequestException:
        raise Exception("Network connection failed")
