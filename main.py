import os
import pandas as pd

from src.data_preprocessing import load_data, preprocess
from src.feature_engineering import create_features
from src.forecasting import train_model, predict
from src.inventory import inventory_optimization

# Create outputs folder
os.makedirs("outputs", exist_ok=True)

print("📥 Loading dataset...")
df = load_data("data/retail_sales.csv")

print("🧹 Preprocessing data...")
df = preprocess(df)

# Aggregate daily sales
print("📊 Aggregating sales...")
df = df.groupby('Date')['Sales'].sum().reset_index()

print("⚙️ Feature engineering...")
df = create_features(df)

print("🤖 Training model...")
model = train_model(df)

print("📈 Predicting...")
df = predict(model, df)

print("📦 Inventory optimization...")
safety_stock, reorder_point, inventory_table = inventory_optimization(df)

print("\n📊 Forecast Data:")
print(df.tail())

print("\n📦 Inventory Table:")
print(inventory_table)

# Save outputs
df.to_csv("outputs/forecast.csv", index=False)
inventory_table.to_csv("outputs/inventory_plan.csv", index=False)

print("\n🎉 Done! Check outputs folder.")