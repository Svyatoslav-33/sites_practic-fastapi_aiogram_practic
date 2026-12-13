from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties

from app.bot.handlers import router as bot_router
from app.core.config import settings

bot = (
    Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    if settings.BOT_TOKEN
    else None
)

storage = MemoryStorage()
dp = Dispatcher(storage=storage)
dp.include_router(bot_router)
