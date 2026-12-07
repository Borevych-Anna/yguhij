from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram import F
from aiogram.types import Message
from aiogram.enums import ParseMode

dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "сиш, камиш, сіжка буде?\n"
        "єслі ти ровний пацан, настрочи чота, а я повторю"
    )


@dp.message(F.text)
async def echo(message: Message):
    await message.answer(message.text)