from prophet import Prophet
import pandas as pd
import joblib


def train_prophet(df):

    prophet_df = df[['Date', 'Total']]
    prophet_df.columns = ['ds', 'y']

    model = Prophet()
    model.fit(prophet_df)

    joblib.dump(model, 'models/prophet_model.pkl')

    return model