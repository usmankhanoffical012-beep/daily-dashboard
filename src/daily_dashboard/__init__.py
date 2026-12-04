import asyncio
import sys
import time

import httpx
from pydantic import ValidationError

from daily_dashboard.api import (
    fetch_air_quality,
    fetch_hijri_today,
    fetch_usd_pkr,
    fetch_weather,
    find_city,
)
from daily_dashboard.cards import (
    DollarCard,
    ErrorCard,
    HijriCard,
    WeatherCard,
    stream_cards,
)
from daily_dashboard.decorators import TIMINGS
from daily_dashboard.storage import RESULTS_FILE, save_results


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
    return city, build_cards(city, rate, temperature, aqi, hijri)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")

    city_name = input("Enter a Pakistani city (for example Karachi): ").strip()
    if not city_name:
        print("No city entered. Please run the program again.")
        return

    try:
        start = time.perf_counter()
        result = asyncio.run(load_cards(city_name))
        elapsed = time.perf_counter() - start
    except httpx.HTTPError:
        print("Could not look up the city. Please check your internet connection and try again.")
        return
    except ValidationError:
        print("The city service sent data in an unexpected format. Please try again later.")
        return

    if result is None:
        print(f"Could not find '{city_name}' in Pakistan. Please check the spelling.")
        return

    city, cards = result
    for card in stream_cards(cards):
        card.show()
        print()

    try:
        save_results(city, cards)
        print(f"Results saved to {RESULTS_FILE}")
    except OSError:
        print("Could not save the results file.")

    print("Time taken by each API call (they run together):")
    for name, seconds in TIMINGS.items():
        print(f"  {name}: {seconds:.2f} seconds")
    print(f"Loaded in {elapsed:.2f} seconds")