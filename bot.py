import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo

# Включаем логирование, чтобы видеть ошибки в консоли
logging.basicConfig(level=logging.INFO)
import os

# Безопасное получение токена из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Ссылка на WebApp (тоже спрячем, чтобы легко менять на хостинге)
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://example.com")

if not BOT_TOKEN:
    exit("Ошибка: Переменная BOT_TOKEN не задана!")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
# Обработчик команды /start
@dp.message(Command("start"))
async def start_command(message: types.Message):
    # Создаем кнопку для открытия Mini App окна
    kb = [
        [
            types.InlineKeyboardButton(
                text="💘 Рассчитать совместимость",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ]
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=kb)
    
    # Отправляем приветственное сообщение
    await message.answer(
        f"Привет, {message.from_user.first_name}! 👋\n\n"
        "Добро пожаловать в приложение **Умный Купидон**.\n"
        "Здесь вы можете узнать совместимость вашей пары.\n\n"
        "Нажмите на кнопку ниже, чтобы запустить приложение! 👇",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )

# Запуск бота
if __name__ == "__main__":
    import asyncio
    async def main():
        await dp.start_polling(bot)
    asyncio.run(main())
