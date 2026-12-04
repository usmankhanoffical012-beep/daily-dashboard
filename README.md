# Daily Dashboard

A command-line Python dashboard that shows the USD to PKR rate, the weather and air quality for any Pakistani city, and today's Islamic date.

## Features
- USD to PKR exchange rate
- Temperature and air quality (US AQI) for a city the user types
- Today's Islamic (Hijri) date
- Last results are saved to `last_results.json`

## Concepts used
- **OOP:** abstract `Card` base class, card subclasses (inheritance, polymorphism), private attributes (encapsulation)
- **API + JSON:** four public APIs return JSON
- **Async:** API calls run together with `asyncio.gather`
- **Pydantic:** API responses are validated before use
- **Decorators:** `timer` and `retry` for API calls
- **Generators:** `stream_cards` yields cards one by one
- **uv:** virtual environment and packages

## Run
    uv sync
    uv run daily-dashboard

## Data sources
- Exchange rates: [Rates By Exchange Rate API](https://www.exchangerate-api.com)
- Weather and air quality: [Open-Meteo.com](https://open-meteo.com) (air quality by CAMS)
- Islamic date: [Aladhan API](https://aladhan.com)

## Notes
- The Islamic date is calendar-based and can differ by one day from Pakistan's moon sighting.
- The dollar rate is a daily reference rate and can differ from money changer rates.