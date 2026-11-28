from daily_dashboard.api import fetch_usd_pkr
from daily_dashboard.cards import DollarCard


def main() -> None:
    rate = fetch_usd_pkr()
    card = DollarCard(rate)
    card.show()