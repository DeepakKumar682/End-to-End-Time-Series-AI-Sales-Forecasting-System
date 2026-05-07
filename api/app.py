from fastapi import FastAPI
import joblib

app = FastAPI()

# Load Model
model = joblib.load('models/arima_model.pkl')


@app.get('/')
def home():
    return {
        'message': 'Forecasting API Running Successfully'
    }


@app.get('/forecast')
def get_forecast():

    prediction = model.forecast(steps=56)

    return {
        'forecast': prediction.tolist()
    }


@app.get('/health')
def health():
    return {
        'status': 'healthy'
    }