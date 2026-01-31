from aiogram import Bot, Dispatcher
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from backend.app.config import settings

# Initialize bot and dispatcher
bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(bot, storage=storage)

async def set_webhook():
    await bot.set_webhook(url=settings.TELEGRAM_WEBHOOK_URL)

async def delete_webhook():
    await bot.delete_webhook()

def setup_handlers():
    from backend.app.telegram.handlers import user, task, admin
    user.setup(dp)
    task.setup(dp)
    admin.setup(dp)
