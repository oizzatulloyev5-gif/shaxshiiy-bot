import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

CHANNEL = "@ozodbekizzatulloyev"

def check_sub(user_id):
    try:
        member = bot.get_chat_member(CHANNEL, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

@bot.message_handler(commands=["start"])
def start(message):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(
        "📢 Kanalga obuna bo‘lish",
        url="https://t.me/ozodbekizzatulloyev"
    ))
    markup.add(InlineKeyboardButton(
        "✅ Tekshirish",
        callback_data="check"
    ))
    bot.send_message(
        message.chat.id,
        "Videolarni ko‘rish uchun kanalga obuna bo‘ling!",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):
    if check_sub(call.from_user.id):
        bot.answer_callback_query(call.id, "Obuna tasdiqlandi!")
        bot.send_message(
            call.message.chat.id,
            "🎉 Xush kelibsiz! Video olish uchun /video buyrug‘ini bosing."
        )
    else:
        bot.answer_callback_query(
            call.id,
            "Avval kanalga obuna bo‘ling!",
            show_alert=True
        )

@bot.message_handler(commands=["video"])
def video(message):
    if check_sub(message.from_user.id):
        bot.send_message(message.chat.id, "Video hali yuklanmagan.")
    else:
        bot.send_message(message.chat.id, "Avval kanalga obuna bo‘ling. /start")

bot.infinity_polling()
