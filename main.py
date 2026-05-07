import pandas as pd

from src.preprocessing import load_and_preprocess_data
from src.feature_engineering import create_features
from src.train_arima import train_arima
from src.train_prophet import train_prophet
from src.train_xgboost import train_xgboost
from src.train_lstm import train_lstm
from src.utils import time_series_split



# Load data

df = load_and_preprocess_data('data/sales_data.csv')

# Feature Engineering

df = create_features(df)

# Features & Target

X = df.drop(['Total', 'Date'], axis=1)

y = df['Total']

# Convert categorical columns

X = pd.get_dummies(X, drop_first=True)

# Convert all columns to float

X = X.astype(float)

y = y.astype(float)

# Time Series Split

X_train, X_test, y_train, y_test = time_series_split(X, y)

# Train Models

arima_model = train_arima(y_train)
prophet_model = train_prophet(df)
xgb_model = train_xgboost(X_train, y_train)
lstm_model = train_lstm(X_train, y_train)

print('All models trained successfully!')