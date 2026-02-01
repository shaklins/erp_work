import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage  # Правильный импорт
from backend.app.config import settings

# Инициализация
bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)  # Или dp = Dispatcher(); dp.storage = storage

async def set_webhook():
    await bot.set_webhook(url=settings.TELEGRAM_WEBHOOK_URL)

async def delete_webhook():
    await bot.delete_webhook()

def setup_handlers():
    from backend.app.telegram.handlers import user, task, admin
    dp.include_router(user.router)
    dp.include_router(task.router)
    dp.include_router(admin.router)

async def main():
    setup_handlers()
    # Удаляем webhook для polling
    await delete_webhook()
    # Запуск polling
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
