from datetime import datetime

import httpx

DOLLAR_URL = "https://open.er-api.com/v6/latest/USD"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
HIJRI_URL = "https://api.aladhan.com/v1/gToH"


def fetch_usd_pkr():
    response = httpx.get(DOLLAR_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data["rates"]["PKR"]


def find_city(name):
    params = {"name": name, "count": 1, "countryCode": "PK"}
    response = httpx.get(GEO_URL, params=params, timeout=10)
    response.raise_for_status()
    results = response.json().get("results")
    if not results:
        return None
    place = results[0]
    return place["name"], place["latitude"], place["longitude"]


def fetch_weather(lat, lon):
    params = {"latitude": lat, "longitude": lon, "current": "temperature_2m"}
    response = httpx.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current"]["temperature_2m"]


def fetch_air_quality(lat, lon):
    params = {"latitude": lat, "longitude": lon, "current": "us_aqi"}
    response = httpx.get(AIR_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["current"]["us_aqi"]


def fetch_hijri_today():
    today = datetime.now().strftime("%d-%m-%Y")
    response = httpx.get(f"{HIJRI_URL}/{today}", timeout=10)
    response.raise_for_status()
    hijri = response.json()["data"]["hijri"]
    return hijri["day"], hijri["month"]["en"], hijri["year"]