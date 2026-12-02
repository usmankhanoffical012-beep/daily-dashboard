from datetime import datetime

DOLLAR_URL = "https://open.er-api.com/v6/latest/USD"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
HIJRI_URL = "https://api.aladhan.com/v1/gToH"


async def fetch_usd_pkr(client):
    response = await client.get(DOLLAR_URL)
    response.raise_for_status()
    data = response.json()
    return data["rates"]["PKR"]


async def find_city(client, name):
    params = {"name": name, "count": 1, "countryCode": "PK"}
    response = await client.get(GEO_URL, params=params)
    response.raise_for_status()
    results = response.json().get("results")
    if not results:
        return None
    place = results[0]
    return place["name"], place["latitude"], place["longitude"]


async def fetch_weather(client, lat, lon):
    params = {"latitude": lat, "longitude": lon, "current": "temperature_2m"}
    response = await client.get(WEATHER_URL, params=params)
    response.raise_for_status()
    return response.json()["current"]["temperature_2m"]


async def fetch_air_quality(client, lat, lon):
    params = {"latitude": lat, "longitude": lon, "current": "us_aqi"}
    response = await client.get(AIR_URL, params=params)
    response.raise_for_status()
    return response.json()["current"]["us_aqi"]


async def fetch_hijri_today(client):
    today = datetime.now().strftime("%d-%m-%Y")
    response = await client.get(f"{HIJRI_URL}/{today}")
    response.raise_for_status()
    hijri = response.json()["data"]["hijri"]
    return hijri["day"], hijri["month"]["en"], hijri["year"]