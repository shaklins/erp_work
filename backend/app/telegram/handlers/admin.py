from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command
from backend.app.telegram.bot import dp
from backend.app.services import task_service, user_service
from backend.app.database import SessionLocal

def setup(dp):
    @dp.message_handler(commands=['approve_task'])
    async def approve_task_command(message: types.Message):
        db = SessionLocal()
        try:
            task_id = int(message.get_args())
            task = task_service.get_task(db, task_id=task_id)

            if not task:
                await message.answer("Задача не найдена.")
                return

            user = user_service.get_user_by_telegram_id(db, message.from_user.id)
            if user.role not in ["project_manager", "admin", "super_admin"]:
                await message.answer("У вас нет прав для подтверждения задач.")
                return

            if not task.is_completed:
                await message.answer("Задача еще не завершена.")
                return

            if task.is_approved:
                await message.answer("Задача уже подтверждена.")
                return

            updated_task = task_service.approve_task(db, task_id=task_id)
            await message.answer(f"Задача '{updated_task.name}' подтверждена.")

        except ValueError:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /approve_task 123")
        finally:
            db.close()

    @dp.message_handler(commands=['reject_task'])
    async def reject_task_command(message: types.Message):
        db = SessionLocal()
        try:
            task_id = int(message.get_args())
            task = task_service.get_task(db, task_id=task_id)

            if not task:
                await message.answer("Задача не найдена.")
                return

            user = user_service.get_user_by_telegram_id(db, message.from_user.id)
            if user.role not in ["project_manager", "admin", "super_admin"]:
                await message.answer("У вас нет прав для отклонения задач.")
                return

            if not task.is_completed:
                await message.answer("Задача еще не завершена.")
                return

            if task.is_approved:
                await message.answer("Задача уже подтверждена и не может быть отклонена.")
                return

            # In a real implementation, we would have a reject_task service method
            # For now, we'll just mark it as not approved
            task.is_approved = False
            db.commit()
            db.refresh(task)

            await message.answer(f"Задача '{task.name}' отклонена.")

        except ValueError:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /reject_task 123")
        finally:
            db.close()
