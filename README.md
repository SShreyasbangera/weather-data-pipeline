# 🌦 Real-Time Weather Data Pipeline & Dashboard

## 📌 Overview

This project is an end-to-end **data engineering pipeline** that fetches real-time weather data from an API, processes it using Python, stores it in a MySQL database, and visualizes it using an interactive dashboard built with Streamlit.

---

## 🚀 Features

* 🌍 Multi-city weather data collection
* 🔄 ETL Pipeline (Extract, Transform, Load)
* 🗄 Data storage using MySQL
* 📊 Interactive dashboard with charts (Plotly + Streamlit)
* 🔐 Secure API key handling using environment variables

---

## 🏗 Tech Stack

* **Python**
* **MySQL**
* **Streamlit**
* **Plotly**
* **REST API (OpenWeather)**

---

## 🔄 Project Workflow

API → Python Script → Data Processing → MySQL Database → Streamlit Dashboard

---

## 📊 Dashboard Preview

![Dashboard](screenshots/dashboard1.png)

---

## ⚙️ How to Run

### 1️⃣ Clone the repository

```bash
git clone https://github.com/SShreyasbangera/weather-data-pipeline.git
cd weather-data-pipeline
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Set API Key

```bash
setx API_KEY "your_api_key"
```

### 4️⃣ Run Data Pipeline

```bash
python main.py
```

### 5️⃣ Run Dashboard

```bash
streamlit run dashboard.py
```

---

## 📈 Key Learnings

* Built a complete ETL pipeline from scratch
* Worked with real-time APIs and JSON data
* Designed database schema and handled data storage
* Created interactive dashboards for data visualization
* Learned secure handling of API keys using environment variables

---

## 💡 Future Improvements

* ⏱ Automate pipeline using Apache Airflow
* ☁️ Deploy using cloud platforms
* 📉 Add predictive analytics (ML models)

---

## 👨‍💻 Author

Shreyas Bangera
