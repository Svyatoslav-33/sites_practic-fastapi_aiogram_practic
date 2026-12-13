"""
Главный файл для запуска FastAPI приложения
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
import logging

from app.core.config import settings
from app.api.v1 import api_router
from app.bot.loader import dp, bot
from app.database import engine, Base

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    bot_task = None
    if bot is not None:
        bot_task = asyncio.create_task(dp.start_polling(bot))
        logger.info("Telegram bot polling started")
    else:
        logger.info("BOT_TOKEN is not set; starting the API without Telegram polling")

    try:
        yield
    finally:
        if bot_task is not None:
            bot_task.cancel()
            try:
                await bot_task
            except asyncio.CancelledError:
                pass
        if bot is not None:
            await bot.session.close()
        await engine.dispose()

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Telegram Bot Admin Template",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
async def root():
    return {
        "message": "Telegram Bot Admin Template работает!",
        "docs": "/docs",
        "bot": "Telegram бот запущен и работает",
        "admin": "Админка доступна на /admin",
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "telegram-bot-admin"}