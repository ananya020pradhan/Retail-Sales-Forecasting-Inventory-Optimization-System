import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess(df):
    # Clean column names
    df.columns = df.columns.str.strip()

    # Convert Date
    df['Date'] = pd.to_datetime(df['Date'])

    # Rename Total Amount → Sales
    df.rename(columns={'Total Amount': 'Sales'}, inplace=True)

    # Sort
    df = df.sort_values('Date')

    # Handle missing values
    df = df.ffill().dropna()

    return df