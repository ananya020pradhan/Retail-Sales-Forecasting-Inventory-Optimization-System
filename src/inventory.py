import pandas as pd
import numpy as np

def inventory_optimization(df):
    avg_demand = df['Predicted'].mean()
    std_dev = df['Predicted'].std()

    lead_time = 7
    service_factor = 1.65

    # Safety Stock
    safety_stock = service_factor * std_dev * np.sqrt(lead_time)

    # Reorder Point
    reorder_point = (avg_demand * lead_time) + safety_stock

    # Simulated current stock
    current_stock = avg_demand * 10

    # Decision logic
    if current_stock <= reorder_point:
        action = "🔴 Reorder Required"
    else:
        action = "🟢 Stock is Sufficient"

    # Inventory Table
    inventory_table = pd.DataFrame({
        "Current Stock": [round(current_stock, 2)],
        "Average Demand": [round(avg_demand, 2)],
        "Safety Stock": [round(safety_stock, 2)],
        "Reorder Point": [round(reorder_point, 2)],
        "Action": [action]
    })

    return safety_stock, reorder_point, inventory_table