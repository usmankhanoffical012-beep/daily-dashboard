import httpx

from daily_dashboard.api import (
    fetch_air_quality,
    fetch_hijri_today,
    fetch_usd_pkr,
    fetch_weather,
    find_city,
)
from daily_dashboard.cards import DollarCard, HijriCard, WeatherCard


def main() -> None:
    city_name = input("Enter a Pakistani city (for example Karachi): ").strip()
    if not city_name:
        print("No city entered. Please run the program again.")
        return

    try:
        place = find_city(city_name)
        if place is None:
            print(f"Could not find '{city_name}' in Pakistan. Please check the spelling.")
            return

        city, lat, lon = place
        rate = fetch_usd_pkr()
        temperature = fetch_weather(lat, lon)
        aqi = fetch_air_quality(lat, lon)
        day, month, year = fetch_hijri_today()
    except httpx.HTTPError:
        print("Could not load data. Please check your internet connection and try again.")
        return

    cards = [
        DollarCard(rate),
        WeatherCard(city, temperature, aqi),
        HijriCard(day, month, year),
    ]
    for card in cards:
        card.show()
        print()