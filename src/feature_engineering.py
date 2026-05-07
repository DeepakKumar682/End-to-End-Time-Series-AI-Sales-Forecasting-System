import pandas as pd


def create_features(df):

    # Lag Features
    df['lag_1'] = df['Total'].shift(1)

    df['lag_7'] = df['Total'].shift(7)

    df['lag_30'] = df['Total'].shift(30)

    # Rolling Features
    df['rolling_mean_7'] = df['Total'].rolling(window=7).mean()

    df['rolling_std_7'] = df['Total'].rolling(window=7).std()

    # Date Features
    df['day_of_week'] = df['Date'].dt.dayofweek

    df['month'] = df['Date'].dt.month

    df['week'] = df['Date'].dt.isocalendar().week

    # Holiday Flag
    holidays = ['2025-01-01', '2025-12-25']

    holidays = pd.to_datetime(holidays)

    df['holiday_flag'] = df['Date'].isin(holidays).astype(int)

    # Drop Nulls
    df = df.dropna()

    return df