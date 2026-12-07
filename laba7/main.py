import asyncio
import os

from aiogram import Bot
from dotenv import load_dotenv

from bot import dp

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")


async def main():
    if not TOKEN:
        raise ValueError("Токен не знайдено у файлі .env")

    bot = Bot(token=TOKEN)

    print("Все гуд, працює")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())