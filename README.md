# 🛒 Retail Sales Forecasting & Inventory Optimization System

---

## 📌 Project Overview

This project is an end-to-end **Retail Analytics System** that combines **Sales Forecasting** and **Inventory Optimization** to help businesses make smarter decisions.

It predicts future demand using Machine Learning and optimizes inventory using business logic such as safety stock and reorder point.

---

## 🎯 Problem Statement

Retail businesses often face:

* ❌ Stockouts (loss of sales)
* ❌ Overstocking (high holding cost)
* ❌ Poor demand prediction

This system solves these problems by:

* ✔ Forecasting future sales
* ✔ Optimizing inventory levels
* ✔ Generating actionable reorder decisions

---

## 💼 Industry Relevance

Systems like this are widely used by:

* Amazon
* Walmart
* Flipkart
* Reliance Retail
* D-Mart

They help in:

* Demand planning
* Supply chain optimization
* Profit maximization

---

## ⚙️ Key Features

### 📊 Sales Forecasting

* Uses Machine Learning (Random Forest)
* Predicts future sales trends based on historical data

### 📦 Inventory Optimization

* Calculates:

  * Safety Stock
  * Reorder Point
* Generates:

  * Stock status (Safe / Reorder Required)
  * Inventory decision table

### 🖥️ Interactive Dashboard

* Built using Streamlit
* User can upload their own dataset
* Real-time predictions and insights

---

## 🏗️ Project Architecture

Dataset → Data Preprocessing → Feature Engineering → ML Model → Forecast → Inventory Logic → Dashboard

---

## 🛠️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Matplotlib / Seaborn
* Streamlit

---

## 📁 Folder Structure

Retail-Sales-Forecasting-Inventory-Optimization-System/

├── data/
├── src/
├── app/
│   └── app.py
├── outputs/
├── requirements.txt
├── main.py
└── README.md

---

## 📂 Dataset Details

The system works with retail datasets containing:

* Date
* Total Amount (treated as Sales)

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies

pip install -r requirements.txt

### 2️⃣ Run main script

python main.py

### 3️⃣ Run Streamlit dashboard

https://retail-sales-forecasting-inventory-optimization-system-brj8sur.streamlit.app/

---

## 📊 Output

### 📈 Forecast Output

* Actual vs Predicted Sales graph

### 📦 Inventory Optimization Output

* Safety Stock
* Reorder Point
* Inventory Decision (Reorder / Safe)

Example:

| Current Stock | Reorder Point | Action              |
| ------------- | ------------- | ------------------- |
| 800           | 1200          | 🔴 Reorder Required |

---

## 🚀 Live Demo

(Add your Streamlit deployed link here)

---



## 💡 Key Learnings

* Time Series Forecasting
* Inventory Optimization Logic
* Real-world Retail Analytics
* End-to-End Machine Learning Pipeline

---

## 🔮 Future Improvements

* Product-wise forecasting
* Multi-store inventory system
* Real-time data integration
* Advanced models (XGBoost, Prophet)

---

## 👩‍💻 Author

**Ananya Pradhan**
BTech IT Student
Aspiring Data Analyst 

---

## 🔗 Connect With Me

💼 LinkedIn: www.linkedin.com/in/ananya-pradhan-10bb462ba

👉 Feel free to connect, collaborate, or discuss opportunities!

---

## ⭐ Support

If you like this project:

* ⭐ Star this repository
* 🔁 Share with others
* 🤝 Connect with me on LinkedIn

