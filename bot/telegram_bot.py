import telebot
from telebot import types
from bot.handlers import get_info, get_founder, get_prediction, handle_intent

API_KEY = "8485038168:AAHAWr5OjbKxxkEzv8uPKh-H68j-MztF5jQ"

bot = telebot.TeleBot(API_KEY)

# Store user context (last action)
user_context = {}

# --- Start with main menu ---
@bot.message_handler(commands=['start'])
def greet_user(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("📈 Predict Price")
    btn2 = types.KeyboardButton("ℹ️ Get Info")
    btn3 = types.KeyboardButton("👨‍💻 Founder Info")
    btn4 = types.KeyboardButton("🙏 Thanks")
    btn5 = types.KeyboardButton("👋 Goodbye")
    markup.add(btn1, btn2, btn3, btn4, btn5)

    bot.send_message(
        message.chat.id,
        "👋 Welcome to *CryptoInsightBot!*\n\nChoose an option below or type your own question.",
        parse_mode="Markdown",
        reply_markup=markup
    )

# --- Coin selection keyboard ---
def coin_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Bitcoin", "Ethereum")
    markup.add("Dogecoin", "Solana")
    markup.add("Cardano")
    markup.add("⬅️ Back to Menu")
    return markup

# --- Year selection keyboard for prediction ---
def year_keyboard(coin):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(f"{coin} 2025", f"{coin} 2027")
    markup.add(f"{coin} 2030", f"{coin} 2040")
    markup.add("⬅️ Back to Coins")
    return markup

# --- Handle user messages ---
@bot.message_handler(func=lambda msg: True)
def reply_to_user(message):
    user_id = message.chat.id
    user_msg = message.text

    # Founder Info
    if user_msg == "👨‍💻 Founder Info":
        user_context[user_id] = "founder"
        bot.send_message(user_id, "👨‍💻 Which coin’s founder do you want to know?", reply_markup=coin_keyboard())
        return

    # Get Info
    if user_msg == "ℹ️ Get Info":
        user_context[user_id] = "info"
        bot.send_message(user_id, "📘 Which coin info do you want?", reply_markup=coin_keyboard())
        return

    # Predict Price
    if user_msg == "📈 Predict Price":
        user_context[user_id] = "predict"
        bot.send_message(user_id, "💹 Select a coin to predict future price:", reply_markup=coin_keyboard())
        return

    # Back to menu
    if user_msg == "⬅️ Back to Menu":
        user_context[user_id] = None
        greet_user(message)
        return

    # Back to coins
    if user_msg == "⬅️ Back to Coins":
        bot.send_message(user_id, "💹 Select a coin:", reply_markup=coin_keyboard())
        return

    # Handle coin selection depending on context
    if user_msg in ["Bitcoin", "Ethereum", "Dogecoin", "Solana", "Cardano"]:
        context = user_context.get(user_id)

        if context == "info":
            response = get_info(user_msg)
            bot.send_message(user_id, response, parse_mode="Markdown")

        elif context == "founder":
            response = get_founder(user_msg)
            bot.send_message(user_id, response, parse_mode="Markdown")

        elif context == "predict":
            user_context[user_id] = f"predict:{user_msg}"  # Save coin
            bot.send_message(user_id, f"📊 Select a year for {user_msg}:", reply_markup=year_keyboard(user_msg))

        else:
            # No context → fallback to NLP
            response = handle_intent(user_msg)
            bot.send_message(user_id, response, parse_mode="Markdown")
        return

    # Handle prediction coin+year
    for coin in ["Bitcoin", "Ethereum", "Dogecoin", "Solana", "Cardano"]:
        for year in ["2025", "2027", "2030", "2040"]:
            if user_msg == f"{coin} {year}":
                response = get_prediction(coin, year)
                bot.send_message(user_id, response, parse_mode="Markdown")
                user_context[user_id] = None  # reset
                return

    # Fallback (free text)
    response = handle_intent(user_msg)
    bot.send_message(user_id, response, parse_mode="Markdown")

print("🤖 Bot with full menu + context is running...")
bot.infinity_polling()
