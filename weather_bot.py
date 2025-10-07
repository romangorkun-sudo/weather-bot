import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# === ВСТАВЬ СВОИ КЛЮЧИ ===
TELEGRAM_TOKEN = "8289219521:AAF7UOU-VhCUH6QN2hj1BF-qef2HF6BqUjo"
OPENWEATHER_API_KEY = "ca0ce4930982d1fce75a1cde66c97525"

# === ФУНКЦИЯ ДЛЯ ПОЛУЧЕНИЯ ПОГОДЫ ===
def get_weather(city: str):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric&lang=ru"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return "❌ Город не найден. Попробуй снова."

    temp = data["main"]["temp"]
    description = data["weather"][0]["description"]
    precipitation = data.get("rain", {}).get("1h", 0)

    return f"🌤 Погода в городе *{city.title()}*:\n" \
           f"🌡 Температура: {temp}°C\n" \
           f"☔ Осадки (за час): {precipitation} мм\n" \
           f"📖 {description.capitalize()}"

# === /start ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bot_username = (await context.bot.get_me()).username
    share_url = f"https://t.me/share/url?url=https://t.me/{bot_username}&text=Попробуй этого классного бота погоды! ☀️"

    keyboard = [
        [InlineKeyboardButton("📤 Поделиться ботом", url=share_url)]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "Привет! 👋 Я бот прогноза погоды.\n"
        "Просто напиши название города, и я покажу температуру и вероятность осадков.\n\n"
        "👇 А ещё ты можешь поделиться мной с друзьями!",
        reply_markup=reply_markup
    )

# === ОБРАБОТКА СООБЩЕНИЙ ===
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    city = update.message.text.strip()
    weather_info = get_weather(city)
    await update.message.reply_text(weather_info, parse_mode="Markdown")

# === ЗАПУСК ===
def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("✅ Бот запущен. Нажми Ctrl+C для остановки.")
    app.run_polling()

if __name__ == "__main__":
    main()