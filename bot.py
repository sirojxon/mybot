import telebot

TOKEN = "8706507641:AAEOavxC31FW3KJl8e2UEoplt_MHtLdVVnY"
bot = telebot.TeleBot(TOKEN)

ALLOWED_USERS = {742061799,1760271513, 8543224504, 1716149593}

chat_ids = set()

@bot.message_handler(commands=['start'])
def start(message):
    # Har bir yangi chatni qo‘shish
    chat_ids.add(message.chat.id)
    bot.reply_to(message, "Bot ishga tayyor ✅")

@bot.message_handler(func=lambda message: True, content_types=['text','photo','video','document','audio'])
def handle_all(message):
    chat_ids.add(message.chat.id)

    if message.from_user.id in ALLOWED_USERS:
        count = 0
        for chat_id in chat_ids:
            try:
                bot.forward_message(chat_id, message.chat.id, message.message_id)
                count += 1
            except:
                try:
                    bot.send_message(chat_id, "Yangi xabar bor! ❗")
                    count += 1
                except:
                    pass

        bot.reply_to(message, f"Yuborildi: {count} ta chatga ✅")
    else:
        bot.reply_to(message, "Siz ruxsatli foydalanuvchi emassiz ❌")

print("Bot ishga tushdi...")
bot.infinity_polling()