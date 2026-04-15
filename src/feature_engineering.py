def create_features(df):
    df['day'] = df['Date'].dt.day
    df['month'] = df['Date'].dt.month
    df['year'] = df['Date'].dt.year

    df['lag_1'] = df['Sales'].shift(1)
    df['rolling_mean'] = df['Sales'].rolling(7).mean()

    df.dropna(inplace=True)

    return df