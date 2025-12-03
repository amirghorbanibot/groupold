
import telebot
from telebot import types

TOKEN =  "8553851249:AAG8WK6E88Xs2qrVc8J8V4OKnTMrKZIbPSM"  # Replace with your actual bot token
bot = telebot.TeleBot(TOKEN)

# Main Menu
def main_menu(chat_id):
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("📝 Order Registration", callback_data="order")
    btn2 = types.InlineKeyboardButton("📢 Our Channel", url="https://t.me/OLDGROUP89")
    btn3 = types.InlineKeyboardButton("💬 Support", url="https://t.me/Ampo89")
    markup.add(btn1, btn2, btn3)
    bot.send_message(chat_id, "🔘 *Main Menu:*", parse_mode="Markdown", reply_markup=markup)

# Payment Message
def send_payment(chat_id):
    text = (
        "💳 *Please make your payment*\n"
        "E3EDNFjiMLkk1akFngr1S7ipdAYxTG7PDcDM6jZ42ifr\n"
        "⚖️ *Currency:* Sol / USDT\n\n"
        "⏳ We are waiting for your payment...\n"
        "✅ Once confirmed, group links will be sent to you.\n"
        "📩 Join them so we can transfer the groups to you."
    )
    markup = types.InlineKeyboardMarkup()
    back_btn = types.InlineKeyboardButton("🔙 Back to Main Menu", callback_data="back_main")
    markup.add(back_btn)
    bot.send_message(chat_id, text, parse_mode="Markdown", reply_markup=markup)

# Start Command
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    bot.send_message(message.chat.id, f"👋 Hello {user_id}\nWelcome to Old Group Bot")
    main_menu(message.chat.id)

# Callback Handler
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    bot.delete_message(call.message.chat.id, call.message.message_id)

    if call.data == "back_main":
        main_menu(call.message.chat.id)

    elif call.data == "order":
        markup = types.InlineKeyboardMarkup(row_width=3)
        years = ["2015","2016","2017","2018","2019","2020","2021","2022","2023"]
        buttons = [types.InlineKeyboardButton(year, callback_data=year) for year in years]
        markup.add(*buttons)
        bot.send_message(call.message.chat.id, "📅 *Choose a year:*", parse_mode="Markdown", reply_markup=markup)

    # Year Options
    elif call.data == "2015":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(types.InlineKeyboardButton("10 Groups – 60$", callback_data="2015_10"))
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    elif call.data == "2016":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("10 Groups – 20$", callback_data="2016_10"),
            types.InlineKeyboardButton("20 Groups – 40$", callback_data="2016_20"),
            types.InlineKeyboardButton("30 Groups – 60$", callback_data="2016_30")
        )
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    elif call.data == "2017":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("25 Groups – 20$", callback_data="2017_25"),
            types.InlineKeyboardButton("35 Groups – 31$", callback_data="2017_35"),
            types.InlineKeyboardButton("45 Groups – 42.5$", callback_data="2017_45")
        )
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    elif call.data == "2018":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("10 Groups – 8$", callback_data="2018_10"),
            types.InlineKeyboardButton("20 Groups – 16$", callback_data="2018_20"),
            types.InlineKeyboardButton("30 Groups – 24$", callback_data="2018_30"),
            types.InlineKeyboardButton("40 Groups – 32$", callback_data="2018_40")
        )
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)
    elif call.data == "2019":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("20 Groups – 12$", callback_data="2019_20"),
            types.InlineKeyboardButton("30 Groups – 18$", callback_data="2019_30"),
            types.InlineKeyboardButton("40 Groups – 24$", callback_data="2019_40")
        )
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    elif call.data == "2020":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(types.InlineKeyboardButton("10 Groups – 6$", callback_data="2020_10"))
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    elif call.data == "2021":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("12 Groups – 5.5$", callback_data="2021_12"),
            types.InlineKeyboardButton("20 Groups – 8$", callback_data="2021_20")
        )
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    elif call.data == "2022":
        markup = types.InlineKeyboardMarkup()
        back_btn = types.InlineKeyboardButton("🔙 Back to Main Menu", callback_data="back_main")
        markup.add(back_btn)
        bot.send_message(call.message.chat.id, "❌ Not available", reply_markup=markup)

    elif call.data == "2023":
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("30 Groups – 9$", callback_data="2023_30"),
            types.InlineKeyboardButton("40 Groups – 14$", callback_data="2023_40"),
            types.InlineKeyboardButton("50 Groups – 20$", callback_data="2023_50")
        )
        bot.send_message(call.message.chat.id, "🎯 *Choose one:*", parse_mode="Markdown", reply_markup=markup)

    # Payment Options
    elif call.data in [
        "2015_10", "2016_10", "2016_20", "2016_30",
        "2017_25", "2017_35", "2017_45",
        "2018_10", "2018_20", "2018_30", "2018_40",
        "2019_20", "2019_30", "2019_40",
        "2020_10", "2021_12", "2021_20",
        "2023_30", "2023_40", "2023_50"
    ]:
        send_payment(call.message.chat.id)

bot.infinity_polling()     