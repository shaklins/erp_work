from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from backend.app.services import task_service, user_service
from backend.app.database import SessionLocal

router = Router()  # Роутер для админских команд

@router.message(Command("approve_task"))
async def approve_task_command(message: Message):
    db = SessionLocal()
    try:
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /approve_task 123")
            db.close()
            return
            
        task_id = int(args[1])
        task = task_service.get_task(db, task_id=task_id)

        if not task:
            await message.answer("Задача не найдена.")
            db.close()
            return

        user = user_service.get_user_by_telegram_id(db, message.from_user.id)
        if user.role not in ["project_manager", "admin", "super_admin"]:
            await message.answer("У вас нет прав для подтверждения задач.")
            db.close()
            return

        if not task.is_completed:
            await message.answer("Задача еще не завершена.")
            db.close()
            return

        if task.is_approved:
            await message.answer("Задача уже подтверждена.")
            db.close()
            return

        updated_task = task_service.approve_task(db, task_id=task_id)
        await message.answer(f"Задача '{updated_task.name}' подтверждена.")

    except ValueError:
        await message.answer("Пожалуйста, укажите ID задачи. Пример: /approve_task 123")
    finally:
        db.close()

@router.message(Command("reject_task"))
async def reject_task_command(message: Message):
    db = SessionLocal()
    try:
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            await message.answer("Пожалуйста, укажите ID задачи. Пример: /reject_task 123")
            db.close()
            return
            
        task_id = int(args[1])
        task = task_service.get_task(db, task_id=task_id)

        if not task:
            await message.answer("Задача не найдена.")
            db.close()
            return

        user = user_service.get_user_by_telegram_id(db, message.from_user.id)
        if user.role not in ["project_manager", "admin", "super_admin"]:
            await message.answer("У вас нет прав для отклонения задач.")
            db.close()
            return

        if not task.is_completed:
            await message.answer("Задача еще не завершена.")
            db.close()
            return

        if task.is_approved:
            await message.answer("Задача уже подтверждена и не может быть отклонена.")
            db.close()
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