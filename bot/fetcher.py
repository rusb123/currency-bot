import aiohttp

OPEN_EXCHANGE_URL = "https://open.er-api.com/v6/latest/{base}"

TRACKED_CURRENCIES = ["EUR", "RUB", "GBP", "JPY", "CNY", "KZT", "TRY", "AED"]


async def fetch_rates(base: str = "USD") -> dict:
    url = OPEN_EXCHANGE_URL.format(base=base)
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            resp.raise_for_status()
            data = await resp.json()

    all_rates = data["rates"]
    return {k: v for k, v in all_rates.items() if k in TRACKED_CURRENCIES}
