# bot/prediction.py

import re
import joblib
import os

# Load trained model
model_path = "models/price_predictor.pkl"

if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    model = None

# Crypto ID mapping (must match training data)
crypto_ids = {
    "bitcoin": 1,
    "ethereum": 2,
    "dogecoin": 3,
    "solana": 4,
    "cardano": 5
}

# Extract year from message
def extract_year(text):
    match = re.search(r"\b(20[2-9][0-9])\b", text)
    if match:
        return int(match.group(1))
    return None

# Predict function
def predict_price(coin_name, text):
    year = extract_year(text)
    if not year:
        return "⚠️ Please mention a valid year like 2025 or 2030."

    if year < 2020 or year > 2035:
        return "⚠️ I can only predict for years between 2020 and 2035."

    coin_id = crypto_ids.get(coin_name.lower())
    if not coin_id:
        return "❌ Sorry, I don’t recognize that coin for prediction."

    if model:
        X = [[coin_id, year]]
        try:
            price = model.predict(X)[0]
            return f"💹 Estimated price of {coin_name.capitalize()} in {year} is **${price:.2f}**"
        except Exception as e:
            return f"❌ Prediction failed: {str(e)}"
    else:
        return "❌ Model not found. Please retrain or check the model path."
