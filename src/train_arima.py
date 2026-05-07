from statsmodels.tsa.statespace.sarimax import SARIMAX
import joblib


def train_arima(train_data):

    model = SARIMAX(
        train_data,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, 12)
    )

    model_fit = model.fit(disp=False)

    joblib.dump(model_fit, 'models/arima_model.pkl')

    return model_fit