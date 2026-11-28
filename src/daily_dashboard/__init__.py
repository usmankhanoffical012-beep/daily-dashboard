import httpx

from daily_dashboard.api import fetch_usd_pkr
from daily_dashboard.cards import DollarCard


def main() -> None:
    try:
        rate = fetch_usd_pkr()
    except httpx.HTTPError:
        print("Could not get the dollar rate. Please check your internet connection and try again.")
        return

    card = DollarCard(rate)
    card.show()