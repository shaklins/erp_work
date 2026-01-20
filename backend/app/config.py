from pydantic import BaseSettings

class Settings(BaseSettings):
    # Database settings
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/time_tracking"
    DATABASE_POOL_SIZE: int = 5
    DATABASE_MAX_OVERFLOW: int = 10

    # JWT settings
    SECRET_KEY: str = "your-secret-key-here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Telegram bot settings
    TELEGRAM_BOT_TOKEN: str = "your-telegram-bot-token"
    TELEGRAM_WEBHOOK_URL: str = "https://your-domain.com/telegram/webhook"

    class Config:
        env_file = ".env"

settings = Settings()
