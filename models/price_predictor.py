# train_model.py (to generate the model)
import numpy as np
import pickle
from sklearn.linear_model import LinearRegression

# Simulated data: [Year, Market Cap, Social Popularity] -> Price
X = np.array([
    [2022, 500, 80],
    [2023, 600, 85],
    [2024, 700, 90]
])
y = np.array([30000, 35000, 40000])  # Simulated price in USD

model = LinearRegression()
model.fit(X, y)

with open('models/price_predictor.pkl', 'wb') as f:
    pickle.dump(model, f)
