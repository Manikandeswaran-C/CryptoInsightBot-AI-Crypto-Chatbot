# bot/train_model.py
import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle
import os

# ✅ Dummy training data (replace this with your actual dataset)
data = pd.DataFrame({
    'timestamp': [1, 2, 3, 4, 5],
    'price': [100, 105, 110, 108, 115]
})

X = data[['timestamp']]
y = data['price']

# ✅ Train model
model = LinearRegression()
model.fit(X, y)

# ✅ Save model
os.makedirs("models", exist_ok=True)
with open("models/price_predictor.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as models/price_predictor.pkl")
