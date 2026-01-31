from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command
from backend.app.telegram.bot import dp
from backend.app.services import task_service, user_service
from backend.app.database import SessionLocal
from datetime import datetime

def setup(dp):
    @dp.message_handler(commands=['my_tasks'])
    async def my_tasks_command(message: types.Message):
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

    @dp.message_handler(commands=['start_task'])
    async def start_task_command(message: types.Message):
        db = SessionLocal()
        try:
            task_id = int(message.get_args())
            task = task_service.get_task(db, task_id=task_id)

            if not task:
                await message.answer("Задача не найдена.")
                return

            user = user_service.get_user_by_telegram_id(db, message.from_user.id)
            if task.worker_id != user.id:
                await message.answer("Это не ваша задача.")
                return

            if task.start_time:
                await message.answer("Эта задача уже начата.")
                return

            updated_task = task_service.start_task(db, task_id=task_id)
            await message.answer(f"Задача '{updated_task.name}' начата в {updated_task.start_time.strftime('%H:%M')}")

        except ValueError:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /start_task 123")
        finally:
            db.close()

    @dp.message_handler(commands=['end_task'])
    async def end_task_command(message: types.Message):
        db = SessionLocal()
        try:
            task_id = int(message.get_args())
            task = task_service.get_task(db, task_id=task_id)

            if not task:
                await message.answer("Задача не найдена.")
                return

            user = user_service.get_user_by_telegram_id(db, message.from_user.id)
            if task.worker_id != user.id:
                await message.answer("Это не ваша задача.")
                return

            if not task.start_time:
                await message.answer("Эта задача еще не начата.")
                return

            if task.end_time:
                await message.answer("Эта задача уже завершена.")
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
