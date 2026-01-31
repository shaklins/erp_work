from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command
from backend.app.telegram.bot import dp
from backend.app.services import user_service
from backend.app.database import SessionLocal

def setup(dp):
    @dp.message_handler(commands=['start'])
    async def start_command(message: types.Message):
        db = SessionLocal()
        user = user_service.get_user_by_telegram_id(db, message.from_user.id)

        if not user:
            # Register new user
            new_user = user_service.create_user(
                db=db,
                user={
                    "telegram_id": message.from_user.id,
                    "username": message.from_user.username,
                    "full_name": message.from_user.full_name,
                    "role": "worker"
                }
            )
            await message.answer(f"Привет, {message.from_user.full_name}! Ты зарегистрирован как работник.")
        else:
            await message.answer(f"Привет, {message.from_user.full_name}! Ты уже зарегистрирован как {user.role}.")

        db.close()

    @dp.message_handler(commands=['help'])
    async def help_command(message: types.Message):
        help_text = """
        Доступные команды:
        /start - Начать работу с ботом
        /help - Показать эту справку
        /my_tasks - Мои задачи
        """
        await message.answer(help_text)
