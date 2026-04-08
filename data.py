import pandas as pd
import numpy as np

def get_demand_data():
    return pd.DataFrame({
        'month': np.arange(1, 13),
        'demand': [120,130,125,140,150,160,170,180,175,165,155,145]
    })

def get_supplier_data():
    return pd.DataFrame({
        'supplier': ['A','B','C'],
        'cost': [10,12,9],
        'lead_time': [5,7,6],
        'reliability': [0.9,0.85,0.8]
    })

def get_logistics_data():
    return pd.DataFrame({
        'route': ['R1','R2','R3'],
        'cost': [100,120,90]
    })