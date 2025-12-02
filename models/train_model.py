# models/train_model.py

import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

#CSV Load 
df = pd.read_csv('data/crypto_price.csv')

X = df[['coin_id', 'year']]
y = df['price']

model = LinearRegression()
model.fit(X, y)

# Save model
os.makedirs('models', exist_ok=True)
joblib.dump(model, 'models/price_predictor.pkl')

print("✅ Model trained and saved!")
