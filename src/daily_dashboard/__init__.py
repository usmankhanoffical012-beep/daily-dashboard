import asyncio
import sys
import time

import httpx

from daily_dashboard.api import (
    fetch_air_quality,
    fetch_hijri_today,
    fetch_usd_pkr,
    fetch_weather,
    find_city,
)
from daily_dashboard.cards import DollarCard, ErrorCard, HijriCard, WeatherCard


def build_cards(city, rate, temperature, aqi, hijri):
    cards = []

    if isinstance(rate, Exception):
        cards.append(ErrorCard("Dollar Rate"))
    else:
        cards.append(DollarCard(rate))

    if isinstance(temperature, Exception):
        cards.append(ErrorCard(f"Weather in {city}"))
    else:
        if isinstance(aqi, Exception):
            aqi = None
        cards.append(WeatherCard(city, temperature, aqi))

    if isinstance(hijri, Exception):
        cards.append(ErrorCard("Islamic Date"))
    else:
        day, month, year = hijri
        cards.append(HijriCard(day, month, year))

    return cards


async def load_cards(city_name):
    async with httpx.AsyncClient(timeout=10) as client:
        place = await find_city(client, city_name)
        if place is None:
            return None

        city, lat, lon = place
        rate, temperature, aqi, hijri = await asyncio.gather(
            fetch_usd_pkr(client),
            fetch_weather(client, lat, lon),
            fetch_air_quality(client, lat, lon),
            fetch_hijri_today(client),
            return_exceptions=True,
        )
    return build_cards(city, rate, temperature, aqi, hijri)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")

    city_name = input("Enter a Pakistani city (for example Karachi): ").strip()
    if not city_name:
        print("No city entered. Please run the program again.")
        return

    try:
        start = time.perf_counter()
        cards = asyncio.run(load_cards(city_name))
        elapsed = time.perf_counter() - start
    except httpx.HTTPError:
        print("Could not look up the city. Please check your internet connection and try again.")
        return

    if cards is None:
        print(f"Could not find '{city_name}' in Pakistan. Please check the spelling.")
        return

    for card in cards:
        card.show()
        print()
    print(f"Loaded in {elapsed:.2f} seconds")