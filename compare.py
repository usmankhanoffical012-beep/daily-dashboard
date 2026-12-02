import asyncio
import time

import httpx

from daily_dashboard.api import (
    fetch_air_quality,
    fetch_hijri_today,
    fetch_usd_pkr,
    fetch_weather,
)

LAT, LON = 24.86, 67.01  # Karachi


async def one_by_one(client):
    await fetch_usd_pkr(client)
    await fetch_weather(client, LAT, LON)
    await fetch_air_quality(client, LAT, LON)
    await fetch_hijri_today(client)


async def together(client):
    await asyncio.gather(
        fetch_usd_pkr(client),
        fetch_weather(client, LAT, LON),
        fetch_air_quality(client, LAT, LON),
        fetch_hijri_today(client),
    )


async def timed(label, runner):
    async with httpx.AsyncClient(timeout=10) as client:
        start = time.perf_counter()
        await runner(client)
        print(f"{label}: {time.perf_counter() - start:.2f} seconds")


async def main():
    for _ in range(2):
        await timed("One by one", one_by_one)
        await timed("Together  ", together)


asyncio.run(main())