import pandas as pd


def load_and_preprocess_data(file_path):

    # Load Dataset
    df = pd.read_csv(file_path)

    # Convert Date Column
    df['Date'] = pd.to_datetime(df['Date'], format='mixed', dayfirst=True)

    # Remove commas from Total column
    df['Total'] = df['Total'].str.replace(',', '')

    # Convert Total to numeric
    df['Total'] = pd.to_numeric(df['Total'])

    # Sort Data
    df = df.sort_values(['State', 'Date'])

    # Handle Missing Values
    df['Total'] = df['Total'].interpolate(method='linear')

    df['Total'] = df['Total'].ffill()

    return df