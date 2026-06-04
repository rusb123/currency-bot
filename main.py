import asyncio
import os
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher

from bot.handlers import router
from bot.scheduler import setup_scheduler, fetch_and_save
from db.database import init_db

load_dotenv()


async def main():
    init_db()

    bot = Bot(token=os.environ["BOT_TOKEN"])
    dp = Dispatcher()
    dp.include_router(router)

    scheduler = setup_scheduler(bot)
    scheduler.start()

    await fetch_and_save()

    print("Bot started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
