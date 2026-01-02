import telebot
import os
import threading
import time

TOKEN = os.environ.get("BOT_TOKEN")
BOT_USERNAME = os.environ.get("BOT_USERNAME")

if not TOKEN or not BOT_USERNAME:
    raise RuntimeError("Не заданы BOT_TOKEN или BOT_USERNAME")

bot = telebot.TeleBot(TOKEN)

# Храним последний chat_id
last_chat_id = None


@bot.message_handler(commands=['start'])
def start(message):
    global last_chat_id
    last_chat_id = message.chat.id

    bot.reply_to(
        message,
        "👋 Бот запущен.\n"
        "⏱ Сейчас начну писать каждые 10 секунд."
    )


@bot.message_handler(content_types=['text'])
def handle_text(message):
    global last_chat_id
    last_chat_id = message.chat.id

    if message.chat.type in ['group', 'supergroup']:
        if BOT_USERNAME in message.text:
            bot.reply_to(message, "👀 Я тут!")


def spam_task():
    """Фоновая задача"""
    while True:
        if last_chat_id:
            try:
                bot.send_message(
                    last_chat_id,
                    "✅ Бот жив и работает"
                )
            except Exception as e:
                print("Ошибка отправки:", e)

        time.sleep(10)


# Запускаем фоновый поток
threading.Thread(target=spam_task, daemon=True).start()

print("🤖 Bot started")
bot.infinity_polling()
