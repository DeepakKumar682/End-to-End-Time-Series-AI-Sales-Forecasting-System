import pandas as pd


def forecast_future(model, periods=56):

    future_forecast = model.forecast(steps=periods)

    return future_forecast