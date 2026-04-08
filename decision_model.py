import pandas as pd
from sklearn.ensemble import RandomForestRegressor

def train_decision_model():
    data = pd.DataFrame({
        'forecast_demand':[150,180,200,220],
        'supplier_cost':[10,12,9,11],
        'lead_time':[5,7,6,5],
        'logistics_cost':[100,120,90,110],
        'order_quantity':[140,170,190,210]
    })

    X = data[['forecast_demand','supplier_cost','lead_time','logistics_cost']]
    y = data['order_quantity']

    model = RandomForestRegressor()
    model.fit(X, y)

    return model

def predict_order(model, demand, cost, lead, logistics):
    input_df = pd.DataFrame({
        'forecast_demand':[demand],
        'supplier_cost':[cost],
        'lead_time':[lead],
        'logistics_cost':[logistics]
    })

    return model.predict(input_df)[0]