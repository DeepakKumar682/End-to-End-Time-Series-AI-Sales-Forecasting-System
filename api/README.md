# End-to-End Forecasting System

## Objective
Forecast next 8 weeks of sales using historical data.

## Models Used
- ARIMA / SARIMA
- Facebook Prophet
- XGBoost
- LSTM

## Features
- Lag Features
- Rolling Statistics
- Seasonality Handling
- Trend Detection
- REST API
- Auto Model Selection

## Run Project

### Install Dependencies

pip install -r requirements.txt

### Run Training

python main.py

### Run API

uvicorn api.app:app --reload

### Open API

http://127.0.0.1:8000/docs