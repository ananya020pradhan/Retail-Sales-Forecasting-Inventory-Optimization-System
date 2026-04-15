import streamlit as st
import pandas as pd

from src.data_preprocessing import preprocess
from src.feature_engineering import create_features
from src.forecasting import train_model, predict
from src.inventory import inventory_optimization

st.set_page_config(page_title="Retail Forecast System", layout="wide")

st.title("🛒 Retail Sales Forecasting & Inventory Optimization")

st.sidebar.title("📂 Instructions")
st.sidebar.info("""
Upload CSV with:
- Date
- Total Amount
""")

uploaded_file = st.file_uploader("Upload your dataset", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)
    st.subheader("📊 Raw Data")
    st.write(df.head())

    try:
        df = preprocess(df)

        # Aggregate daily sales
        df = df.groupby('Date')['Sales'].sum().reset_index()

        df = create_features(df)

        model = train_model(df)
        df = predict(model, df)

        safety_stock, reorder_point, inventory_table = inventory_optimization(df)

        # Charts
        st.subheader("📈 Sales Forecast")
        st.line_chart(df[['Sales', 'Predicted']])

        # Inventory Table
        st.subheader("📦 Inventory Optimization")
        st.dataframe(inventory_table)

        if "Reorder" in inventory_table["Action"][0]:
            st.error("⚠️ Reorder Required!")
        else:
            st.success("✅ Stock is sufficient")

        # Data preview
        st.subheader("📋 Final Data")
        st.write(df.tail())

    except Exception as e:
        st.error(f"Error: {e}")

else:
    st.info("👆 Upload a CSV file to begin")