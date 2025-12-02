import json
import os
from bot.prediction import predict_price

# --- Load static crypto info ---
info_path = os.path.join("bot", "crypto_info.json")
with open(info_path, "r") as f:
    raw_data = json.load(f)

# Convert all keys to lowercase for easy matching
crypto_data = {k.lower(): v for k, v in raw_data.items()}


# --- Handle Info ---
def get_info(coin):
    coin = coin.lower()
    if coin in crypto_data:
        info = crypto_data[coin]
        return f"🪙 {coin.capitalize()} was launched in {info['year']} by {info['founder']}.\nDescription: {info['description']}"
    return "❌ Sorry, I couldn’t find that crypto in my database."


# --- Handle Founder ---
def get_founder(coin):
    coin = coin.lower()
    if coin in crypto_data:
        return f"👨‍💻 {coin.capitalize()} was founded by {crypto_data[coin]['founder']}."
    return "❌ I don't have the founder info for that coin."


# --- Handle Prediction ---
def get_prediction(coin, year_text):
    return predict_price(coin, year_text)


# --- Main Intent Handler ---
def handle_intent(message_text):
    msg = message_text.lower()

    # Greeting
    if any(x in msg for x in ["hi", "hello", "hey"]):
        return "👋 Welcome! Ask me about crypto info, founders, or price predictions."

    # Info
    for coin in crypto_data.keys():
        if f"about {coin}" in msg or f"what is {coin}" in msg or coin in msg and "info" in msg:
            return get_info(coin)

    # Founder
    for coin in crypto_data.keys():
        if "founder" in msg and coin in msg:
            return get_founder(coin)

    # Prediction
    for coin in crypto_data.keys():
        if "price" in msg and coin in msg:
            return get_prediction(coin, message_text)

    # Thanks
    if "thanks" in msg or "thank you" in msg:
        return "🙏 You're welcome!"

    # Goodbye
    if "bye" in msg or "goodbye" in msg:
        return "👋 See you later!"

    return "🤖 Hmm... I didn’t understand that. Try asking about a crypto coin or future price prediction."
