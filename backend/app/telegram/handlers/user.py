from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext  # Если используете FSM
from backend.app.services import user_service
from backend.app.database import SessionLocal

router = Router()  # Собственный роутер для user

@router.message(Command("start"))
async def start_command(message: Message):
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

@router.message(Command("help"))
async def help_command(message: Message):
    help_text = """
Доступные команды:
/start - Начать работу с ботом
/help - Показать эту справку
/my_tasks - Мои задачи
    """
    await message.answer(help_text)