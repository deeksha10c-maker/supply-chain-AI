from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_demand(data):
    X = data[['month']]
    y = data['demand']

    model = LinearRegression()
    model.fit(X, y)

    future = np.array([[13], [14], [15]])
    forecast = model.predict(future)

    return forecast