# 🦠 COVID-19 Analytics Portal

An interactive COVID-19 data analytics platform built using Python, Streamlit, FastAPI, and Machine Learning.

## 🌐 Live Project

- **Live Dashboard:** [COVID-19 Analytics Portal](https://covid-19-analytics-app-tkkghori.streamlit.app/)
- **FastAPI Backend:** [COVID-19 Analytics API](https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/)
- **API Documentation:** [Swagger UI](https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/docs)

---

## 📌 Project Overview

The COVID-19 Analytics Portal is a data analytics project designed to explore COVID-19 patient records, analyze medical conditions, visualize health statistics, and demonstrate machine learning classification.

The platform provides an interactive dashboard where users can explore patient statistics and analytical insights.

## 🎯 Project Objectives

- Analyze COVID-19 patient data.
- Explore patient demographics and medical conditions.
- Visualize COVID-19 statistics using interactive charts.
- Examine relationships between patient characteristics and recorded deaths.
- Demonstrate machine learning classification.
- Connect a Streamlit dashboard with a FastAPI backend.

## 📊 Dataset Information

**Dataset Name:** COVID-19 Dataset  
**Dataset Author:** Meir Nizri  
**Source:** Kaggle

[View COVID-19 Dataset on Kaggle](https://www.kaggle.com/datasets/meirnizri/covid19-dataset)

The dataset contains information about COVID-19 patients, including symptoms, medical history, and patient status.

### Dataset Processing

- Removed duplicate records.
- Handled missing and invalid values.
- Cleaned relevant columns.
- Prepared data for exploratory data analysis.
- Created additional analytical features.

**Cleaned Dataset Records:** 236,526

## 🚀 Dashboard Features

### 1. Home Page
- Project introduction.
- Platform overview.
- Navigation to other sections.

### 2. Dashboard
- Total patients.
- Male and female patients.
- Hospitalized patients.
- Outpatients.
- Recorded deaths.
- Interactive data visualizations.

### 3. Exploratory Data Analysis (EDA)
- Age-related analysis.
- Gender analysis.
- Patient-type analysis.
- Medical conditions analysis.
- ICU and pneumonia analysis.

### 4. Machine Learning
- COVID-19 death classification experiment.
- Model performance evaluation.
- Classification report.
- Confusion matrix.

### 5. FastAPI Integration
The dashboard connects with a FastAPI backend deployed on Cloudflare Workers.

Available API endpoints:

| Endpoint | Description |
|---|---|
| `/` | API welcome message |
| `/health` | API health check |
| `/statistics` | COVID-19 summary statistics |
| `/docs` | Interactive API documentation |

## 🤖 Machine Learning Results

The saved model evaluation results include:

| Metric | Score |
|---|---:|
| Accuracy | 75.32% |
| Precision | 62.53% |
| Recall | 62.38% |
| F1 Score | 62.45% |

These results represent an experimental classification project and are not intended for medical diagnosis or clinical decision-making.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- FastAPI
- Scikit-learn
- Cloudflare Workers
- Git and GitHub

## 📁 Project Structure

```text
COVID_EDA_Project/
│
├── COVID_Dashboard/
│   ├── website.py
│   ├── dashboard.py
│   ├── dashboard_web.py
│   └── dashboard_backup.py
│
├── cloudflare-api/
│   └── withered-breeze-e62e/
│       ├── src/
│       │   └── entry.py
│       └── wrangler.jsonc
│
├── data/
│   ├── covid19.csv
│   └── covid19_cleaned_copy.csv
│
├── Machine_Learning_Results/
│   ├── classification_report.csv
│   ├── covid_death_model.pkl
│   ├── covid_predictions.csv
│   ├── covid_scaler.pkl
│   └── ml_model_results.csv
│
├── notebooks/
├── reports/
├── docs/
├── scripts/
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/kkghori23-ops/COVID-19-Analytics-Portal.git
```

### Step 2: Open Project Folder

```bash
cd COVID-19-Analytics-Portal
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Open Dashboard Folder

```bash
cd COVID_Dashboard
```

### Step 5: Run Streamlit Application

```bash
streamlit run website.py
```

The application will open in your browser.

## ☁️ Deployment

The project uses:

- **Streamlit Community Cloud** for dashboard hosting.
- **Cloudflare Workers** for FastAPI backend deployment.
- **GitHub** for source code management.

## 👨‍💻 Developer

**TARIQ KK**

COVID-19 Analytics Project | 2026

---

## ⚠️ Disclaimer

This project is developed for educational, analytical, and demonstration purposes only. Its machine learning results should not be used for medical diagnosis or treatment decisions.

## ⭐ Acknowledgement

Special thanks to Meir Nizri for providing the COVID-19 dataset on Kaggle.