from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from backend.app.services import task_service, user_service
from backend.app.database import SessionLocal
from datetime import datetime

router = Router()  # Роутер для задач

@router.message(Command("my_tasks"))
async def my_tasks_command(message: Message):
    db = SessionLocal()
    user = user_service.get_user_by_telegram_id(db, message.from_user.id)

    if not user:
        await message.answer("Вы не зарегистрированы в системе. Пожалуйста, используйте /start")
        db.close()
        return

    tasks = task_service.get_tasks(db)
    worker_tasks = [t for t in tasks if t.worker_id == user.id]

    if not worker_tasks:
        await message.answer("У вас нет назначенных задач.")
    else:
        response = "Ваши задачи:\n\n"
        for task in worker_tasks:
            status = "✅ Завершена" if task.is_completed else "⏳ В процессе"
            if task.is_approved:
                status = "✅ Подтверждена"
            response += f"📌 {task.name}\n" \
                       f"   Сделка: {task.deal.name}\n" \
                       f"   Плановая дата: {task.planned_date.strftime('%d.%m.%Y')}\n" \
                       f"   Статус: {status}\n\n"

        await message.answer(response)

    db.close()

@router.message(Command("start_task"))
async def start_task_command(message: Message):
    db = SessionLocal()
    try:
        args = message.text.split(maxsplit=1)  # Получаем аргументы после команды
        if len(args) < 2:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /start_task 123")
            db.close()
            return
            
        task_id = int(args[1])
        task = task_service.get_task(db, task_id=task_id)

        if not task:
            await message.answer("Задача не найдена.")
            db.close()
            return

        user = user_service.get_user_by_telegram_id(db, message.from_user.id)
        if task.worker_id != user.id:
            await message.answer("Это не ваша задача.")
            db.close()
            return

        if task.start_time:
            await message.answer("Эта задача уже начата.")
            db.close()
            return

        updated_task = task_service.start_task(db, task_id=task_id)
        await message.answer(f"Задача '{updated_task.name}' начата в {updated_task.start_time.strftime('%H:%M')}")

    except ValueError:
        await message.answer("Пожалуйста, укажите ID задачи. Пример: /start_task 123")
    finally:
        db.close()

@router.message(Command("end_task"))
async def end_task_command(message: Message):
    db = SessionLocal()
    try:
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /end_task 123")
            db.close()
            return
            
        task_id = int(args[1])
        task = task_service.get_task(db, task_id=task_id)

        if not task:
            await message.answer("Задача не найдена.")
            db.close()
            return

        user = user_service.get_user_by_telegram_id(db, message.from_user.id)
        if task.worker_id != user.id:
            await message.answer("Это не ваша задача.")
            db.close()
            return

        if not task.start_time:
            await message.answer("Эта задача еще не начата.")
            db.close()
            return

        if task.end_time:
            await message.answer("Эта задача уже завершена.")
            db.close()
            return

        updated_task = task_service.end_task(db, task_id=task_id)
        duration = updated_task.duration.total_seconds() / 3600
        await message.answer(
            f"Задача '{updated_task.name}' завершена.\n"
            f"Время работы: {duration:.2f} часов"
        )

    except ValueError:
        await message.answer("Пожалуйста, укажите ID задачи. Пример: /end_task 123")
    finally:
        db.close()