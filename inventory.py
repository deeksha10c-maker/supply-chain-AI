import numpy as np

def calculate_eoq(demand, ordering_cost=50, holding_cost=2):
    return np.sqrt((2 * demand * ordering_cost) / holding_cost)