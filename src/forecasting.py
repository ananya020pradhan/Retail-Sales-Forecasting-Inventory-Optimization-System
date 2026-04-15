from sklearn.ensemble import RandomForestRegressor

def train_model(df):
    X = df[['day', 'month', 'year', 'lag_1', 'rolling_mean']]
    y = df['Sales']

    model = RandomForestRegressor()
    model.fit(X, y)

    return model

def predict(model, df):
    X = df[['day', 'month', 'year', 'lag_1', 'rolling_mean']]
    df['Predicted'] = model.predict(X)

    return df