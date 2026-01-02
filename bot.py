import telebot
import os

# Берём токен и имя бота из переменных окружения
TOKEN = os.environ.get("8004347725:AAHRB7dcbdUBjR_IMMr2R-52dE9NFEn0Cyo")
BOT_USERNAME = os.environ.get("Eskimo_Schedule_Bot")

if not TOKEN or not BOT_USERNAME:
    raise RuntimeError("Не заданы BOT_TOKEN или BOT_USERNAME")

bot = telebot.TeleBot(TOKEN)

# Обработка команды /start
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "👋 Бот запущен и работает 24/7!"
    )

# Обработка обычных сообщений
@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.chat.type in ['group', 'supergroup']:
        if BOT_USERNAME in message.text:
            bot.reply_to(
                message,
                f"👀 Меня позвали!\n"
                f"🕒 Сейчас {message.date}"
            )

print("🤖 Bot started")
bot.infinity_polling()
