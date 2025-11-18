from aiogram import Bot, Dispatcher, types
from aiogram.types import ParseMode
import asyncio
import logging
import os

logging.basicConfig(level=logging.INFO)

API_TOKEN = os.getenv("TOKEN")
if not API_TOKEN:
    raise ValueError("Не задано токен бота. Додайте змінну середовища TOKEN на Render!")

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

TRIGGER = "всєкрутиєрєбята"

USERS_TO_MENTION_IDS = {
    5993302544,
    1422461417,
    7202084657,
    885686111,
    6314655142,
    1237426755,
    1160012201,
    997506567,
    7319225803,
    654429058,
}

@dp.message_handler()
async def handler(message: types.Message):
    text = message.text or ""

    if TRIGGER.lower() in text.lower():
        if not USERS_TO_MENTION_IDS:
            await message.answer("Список користувачів порожній 😢")
            return

        mentions = " ".join([
            f"<a href='tg://user?id={uid}'>Крутой парєнь</a>"
            for uid in USERS_TO_MENTION_IDS
        ])
        await message.answer(mentions, parse_mode=ParseMode.HTML)

async def main():
    await dp.start_polling()

if __name__ == "__main__":
    asyncio.run(main())
