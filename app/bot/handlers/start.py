from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router(name="basic-commands")


@router.message(CommandStart())
async def start_command(message: Message) -> None:
    await message.answer(
        "Здравствуйте! Я бот магазина. Используйте /help, чтобы узнать доступные команды."
    )


@router.message(Command("help"))
async def help_command(message: Message) -> None:
    await message.answer(
        "Доступные команды:\n"
        "/start — приветствие\n"
        "/help — список команд"
    )