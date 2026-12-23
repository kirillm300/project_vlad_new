import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from database import init_db
from handlers import router

# ВСТАВЬ СВОЙ ТОКЕН СЮДА
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

async def main():
    # Инициализация БД
    init_db()
    
    # Создание бота и диспетчера
    bot = Bot(token=BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    
    # Подключение роутера с хендлерами
    dp.include_router(router)
    
    # Запуск
    logging.basicConfig(level=logging.INFO)
    logging.info("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())