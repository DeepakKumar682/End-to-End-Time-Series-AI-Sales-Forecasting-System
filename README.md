# 🚀 End-to-End AI Sales Forecasting System

A production-ready **Time Series Forecasting System** built using Machine Learning, Deep Learning, and FastAPI for future sales prediction.

---

# 📌 Project Overview

This project forecasts future sales using historical sales data and multiple forecasting models including:

- 📈 ARIMA / SARIMA
- 🤖 Facebook Prophet
- ⚡ XGBoost
- 🧠 LSTM Deep Learning

The system performs:

✅ Data Preprocessing  
✅ Feature Engineering  
✅ Model Training  
✅ Forecast Generation  
✅ REST API Deployment  
✅ Swagger API Testing  

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Pandas & NumPy | Data Processing |
| Scikit-learn | ML Utilities |
| Statsmodels | ARIMA Modeling |
| Prophet | Time Series Forecasting |
| TensorFlow / Keras | LSTM Deep Learning |
| FastAPI | Backend API |
| Uvicorn | API Server |
| Docker | Containerization |

---

# 📂 Project Structure

```bash
forecasting-system/
│
├── api/
│   └── app.py
│
├── data/
│   └── sales_data.csv
│
├── models/
│   ├── arima_model.pkl
│   ├── prophet_model.pkl
│   ├── xgboost_model.pkl
│   └── lstm_model.h5
│
├── notebooks/
│
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train_arima.py
│   ├── train_prophet.py
│   ├── train_xgboost.py
│   └── train_lstm.py
│
├── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

---

# ⚙️ Features Implemented

## 🔹 Data Preprocessing

- Missing value handling
- Date conversion
- Sorting & cleaning
- Numeric conversion

---

## 🔹 Feature Engineering

- Lag Features
- Rolling Mean
- Rolling Standard Deviation
- Week Feature
- Month Feature
- Holiday Flag
- Day of Week Feature

---

# 📊 Forecasting Models

## 1️⃣ ARIMA / SARIMA
Traditional statistical forecasting model for trend and seasonality.

## 2️⃣ Facebook Prophet
Handles trend, seasonality, and holiday effects automatically.

## 3️⃣ XGBoost
Machine learning model for advanced regression forecasting.

## 4️⃣ LSTM
Deep learning model for sequential pattern learning.

---

# 🚀 Running the Project

## Step 1 — Create Virtual Environment

```bash
python -m venv venv
```

---

## Step 2 — Activate Environment

### Windows

```bash
venv\Scripts\activate
```

---

## Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4 — Train Models

```bash
python main.py
```

Expected Output:

```bash
All models trained successfully!
```

---

## Step 5 — Run FastAPI Server

```bash
uvicorn api.app:app --reload
```

---

# 🌐 Swagger API Documentation

Open in browser:

```bash
http://127.0.0.1:8000/docs
```

---

# 🔌 API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Home API |
| `/forecast` | Forecast future sales |
| `/health` | API health check |

---

# 📈 Forecast API Example

## GET `/forecast`

### Response

```json
{
  "forecast": [
    850130575.27,
    853745564.68,
    853594068.42
  ]
}
```

---

# 📸 Project Output

## Swagger Dashboard

- Interactive API testing using Swagger UI
- REST API prediction serving

## Forecast Output

- Future sales prediction generated successfully

---

# 🧠 Key Concepts Used

- Time Series Forecasting
- Feature Engineering
- REST APIs
- FastAPI
- Model Serialization
- Deep Learning
- Machine Learning
- Swagger Documentation

---

# 💼 Real-World Applications

- Retail Sales Forecasting
- Demand Prediction
- Inventory Planning
- Supply Chain Optimization
- Financial Forecasting

---

# 🎯 Interview Explanation

> Developed a production-ready end-to-end forecasting system using ARIMA, Prophet, XGBoost, and LSTM models. The system performs preprocessing, feature engineering, forecasting, and serves predictions through FastAPI REST APIs with Swagger documentation.

---

# 👨‍💻 Author

### Deepak Kumar

Production & Industrial Engineering  
Delhi Technological University (DTU)

---

# ⭐ Future Improvements

- Streamlit Dashboard
- Cloud Deployment
- CI/CD Integration
- Real-Time Forecasting
- Automated Retraining Pipeline

---

# 📜 License

This project is developed for educational and internship case study purposes.
