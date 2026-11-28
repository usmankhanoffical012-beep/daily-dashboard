import httpx

DOLLAR_URL = "https://open.er-api.com/v6/latest/USD"


def fetch_usd_pkr():
    response = httpx.get(DOLLAR_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    return data["rates"]["PKR"]