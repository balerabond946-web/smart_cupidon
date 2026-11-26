import asyncio
import logging
import os
from aiohttp import web
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import LabeledPrice, PreCheckoutQuery, WebAppInfo
from calculations import calculate_compatibility

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://amvera.tech")

if not BOT_TOKEN:
    exit("Ошибка: Переменная BOT_TOKEN не задана!")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_command(message: types.Message):
    kb = [[
        types.InlineKeyboardButton(
            text="💘 Рассчитать совместимость",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    ]]
    keyboard = types.InlineKeyboardMarkup(inline_keyboard=kb)
    await message.answer(
        f"Привет, {message.from_user.first_name}! 👋\n\n"
        "Добро пожаловать в приложение **Умный Купидон** 💘\n"
        "Здесь вы можете узнать совместимость пары по знакам зодиака.\n\n"
        "Нажмите кнопку ниже, чтобы запустить приложение:",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )


# Обязательное подтверждение платежа в Telegram Stars
@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await pre_checkout_query.answer(ok=True)


# Уведомление в чат после успешной оплаты
@dp.message(F.successful_payment)
async def process_successful_payment(message: types.Message):
    await message.answer("💖 Оплата 10 ⭐ прошла успешно! Результат уже открыт в приложении.")


# --- Веб-сервер для Mini App ---
async def handle_index(request):
    return web.FileResponse("templates/index.html")


async def handle_create_invoice(request):
    data = await request.json()
    n1 = data.get("name1", "Партнёр 1")
    n2 = data.get("name2", "Партнёр 2")

    invoice_link = await bot.create_invoice_link(
        title="Расчёт совместимости 💘",
        description=f"Точный прогноз для пары: {n1} и {n2}",
        payload=f"compat_{n1}_{n2}",
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label="Совместимость", amount=10)]
    )
    return web.json_response({"invoice_link": invoice_link})


async def handle_calculate(request):
    data = await request.json()
    z1 = data.get("zodiac1", "oven")
    z2 = data.get("zodiac2", "oven")
    result = calculate_compatibility(z1, z2)
    return web.json_response(result)


async def main():
    app = web.Application()
    app.router.add_get("/", handle_index)
    app.router.add_post("/create-invoice", handle_create_invoice)
    app.router.add_post("/calculate", handle_calculate)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", 80)
    await site.start()
    logging.info("Веб-сервер запущен на порту 80")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
