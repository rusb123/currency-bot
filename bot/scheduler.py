from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram import Bot

from bot.fetcher import fetch_rates
from db.database import save_rates, get_latest_rates, get_all_subscribers


async def fetch_and_save():
    rates = await fetch_rates("USD")
    save_rates("USD", rates)
    return rates


async def daily_broadcast(bot: Bot):
    rates = await fetch_and_save()
    subscribers = get_all_subscribers()

    for user_id, currencies in subscribers.items():
        lines = ["📊 <b>Ежедневный курс валют</b>\n"]
        for currency in currencies:
            rate = rates.get(currency)
            if rate:
                lines.append(f"  {currency}: <code>{rate:.4f}</code> USD")
        try:
            await bot.send_message(user_id, "\n".join(lines), parse_mode="HTML")
        except Exception:
            pass


def setup_scheduler(bot: Bot) -> AsyncIOScheduler:
    scheduler = AsyncIOScheduler()
    scheduler.add_job(fetch_and_save, "interval", hours=1)
    scheduler.add_job(daily_broadcast, "cron", hour=9, minute=0, args=[bot])
    return scheduler
