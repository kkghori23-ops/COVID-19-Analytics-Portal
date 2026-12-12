\# COVID-19 Analytics Portal

\## Project Documentation



\*\*Project Name:\*\* COVID-19 Analytics Portal  

\*\*Developer:\*\* TARIQ KK  

\*\*Year:\*\* 2026  

\*\*Project Type:\*\* Data Analytics, Data Visualization, Machine Learning and API Integration



---



\# 1. Introduction



The COVID-19 Analytics Portal is an interactive data analytics platform developed to explore COVID-19 patient records, analyze medical conditions, visualize statistical information, and demonstrate machine learning classification.



The project combines Python-based data analysis with an interactive Streamlit dashboard and a FastAPI backend deployed using Cloudflare Workers.



The main purpose is to transform raw COVID-19 patient data into meaningful statistical information and visual insights.



\# 2. Project Objectives



The main objectives are:



1\. Analyze COVID-19 patient records.

2\. Clean and preprocess the dataset.

3\. Explore patient demographics and medical conditions.

4\. Create interactive data visualizations.

5\. Analyze recorded deaths and patient characteristics.

6\. Develop an experimental machine learning classification model.

7\. Build an interactive web dashboard.

8\. Integrate a FastAPI backend with the dashboard.

9\. Deploy the application using cloud hosting services.



\# 3. Project Architecture



The project consists of three main components:



\### A. Data Analytics Layer



This component handles the COVID-19 dataset and performs:



\- Data loading.

\- Data cleaning.

\- Missing-value handling.

\- Duplicate removal.

\- Exploratory Data Analysis (EDA).

\- Statistical analysis.

\- Data visualization.



\### B. Frontend Layer



The frontend is developed using Streamlit.



Its responsibilities include:



\- Displaying the Home page.

\- Providing the interactive Dashboard.

\- Showing project information.

\- Presenting statistical results and visualizations.

\- Connecting with the FastAPI backend.



\### C. Backend Layer



The backend uses FastAPI and is deployed on Cloudflare Workers.



It provides API endpoints for:



\- API welcome message.

\- Health checking.

\- COVID-19 summary statistics.

\- Interactive API documentation.



\## Architecture Diagram



```text

&nbsp;            USER

&nbsp;              |

&nbsp;              v

&nbsp;      STREAMLIT FRONTEND

&nbsp;              |

&nbsp;       +------+------+

&nbsp;       |             |

&nbsp;       v             v

&nbsp;  HOME PAGE      DASHBOARD

&nbsp;                     |

&nbsp;            +--------+--------+

&nbsp;            |                 |

&nbsp;            v                 v

&nbsp;       DATA ANALYSIS       FASTAPI

&nbsp;            |                 |

&nbsp;            v                 v

&nbsp;      COVID-19 DATA     CLOUDFLARE WORKERS

&nbsp;                              |

&nbsp;                              v

&nbsp;                      API STATISTICS

```



\# 4. Dataset Overview



The project uses the COVID-19 Dataset provided by Meir Nizri on Kaggle.



\*\*Dataset Source:\*\*  

https://www.kaggle.com/datasets/meirnizri/covid19-dataset



The dataset contains COVID-19 patient information, including demographic characteristics, symptoms, medical history, and patient status.



\### Dataset Processing



The data preparation process includes:



\- Removing duplicate records.

\- Handling missing values.

\- Identifying invalid values.

\- Cleaning relevant columns.

\- Preparing data for analysis.

\- Creating additional analytical features.



\*\*Cleaned Dataset Records:\*\* 236,526



\# 5. Dashboard Modules



\## 5.1 Home Page



The Home page introduces the COVID-19 Analytics Portal.



It provides:



\- Project introduction.

\- Platform overview.

\- Navigation options.

\- Information about the project.



\## 5.2 Dashboard



The Dashboard displays important COVID-19 statistics.



Key Performance Indicators (KPIs):



\- Total Patients: 236,526

\- Female Patients: 107,023

\- Male Patients: 129,503

\- Hospitalized Patients: 136,644

\- Outpatients: 99,882

\- Recorded Deaths: 75,965



These figures represent the project's current summary statistics.



\## 5.3 Exploratory Data Analysis



EDA helps identify patterns and relationships in the dataset.



Analysis areas include:



\- Age analysis.

\- Gender analysis.

\- Patient-type analysis.

\- Death analysis.

\- ICU analysis.

\- Pneumonia analysis.

\- Diabetes analysis.

\- Hypertension analysis.

\- Obesity analysis.



\## 5.4 Machine Learning Module



The project includes an experimental COVID-19 death classification model.



Model evaluation metrics:



| Metric | Score |

|---|---:|

| Accuracy | 75.32% |

| Precision | 62.53% |

| Recall | 62.38% |

| F1 Score | 62.45% |



Additional evaluation outputs include:



\- Classification Report.

\- Confusion Matrix.

\- Prediction Results.



These results are intended for educational analysis, not medical diagnosis.



\# 6. FastAPI Backend Integration



FastAPI provides backend API functionality for the project.



The backend is deployed on Cloudflare Workers.



\### API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | API welcome message |

| GET | `/health` | Check API health |

| GET | `/statistics` | Retrieve COVID-19 statistics |

| GET | `/docs` | Interactive Swagger documentation |



\### API Integration Workflow



1\. The user opens the Streamlit dashboard.

2\. The dashboard connects to the deployed API.

3\. The API provides health status and summary statistics.

4\. The dashboard displays the retrieved information.



\# 7. Technologies and Tools



| Technology | Purpose |

|---|---|

| Python | Main programming language |

| Pandas | Data manipulation |

| NumPy | Numerical operations |

| Matplotlib | Data visualization |

| Plotly | Interactive charts |

| Streamlit | Web dashboard |

| FastAPI | Backend API |

| Scikit-learn | Machine learning |

| Cloudflare Workers | Backend deployment |

| Git | Version control |

| GitHub | Source code hosting |

| Streamlit Community Cloud | Dashboard deployment |



\# 8. Project Directory Structure



```text

COVID\_EDA\_Project/

│

├── COVID\_Dashboard/

│   ├── website.py

│   ├── dashboard.py

│   ├── dashboard\_web.py

│   └── dashboard\_backup.py

│

├── cloudflare-api/

│   └── withered-breeze-e62e/

│       ├── src/

│       │   └── entry.py

│       └── wrangler.jsonc

│

├── data/

│   ├── covid19.csv

│   └── covid19\_cleaned\_copy.csv

│

├── Machine\_Learning\_Results/

│   ├── classification\_report.csv

│   ├── covid\_death\_model.pkl

│   ├── covid\_predictions.csv

│   ├── covid\_scaler.pkl

│   └── ml\_model\_results.csv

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



\# 9. Deployment Information



The project uses cloud services for online accessibility.



\### Frontend Deployment



Platform: Streamlit Community Cloud



Live Application:  

https://covid-19-analytics-app-tkkghori.streamlit.app/



\### Backend Deployment



Platform: Cloudflare Workers



API URL:  

https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/



API Documentation:  

https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/docs



\### Source Code



Platform: GitHub



Repository:  

https://github.com/kkghori23-ops/COVID-19-Analytics-Portal



\# 10. Project Outcomes



The project demonstrates the practical use of:



\- Data cleaning and preprocessing.

\- Exploratory Data Analysis.

\- Statistical analysis.

\- Interactive data visualization.

\- Machine learning classification.

\- REST API development.

\- Frontend and backend integration.

\- Cloud deployment.

\- Git and GitHub version control.



\# 11. Future Improvements



Possible future improvements include:



1\. Add more interactive visualizations.

2\. Improve dashboard performance.

3\. Connect API statistics directly to processed dataset outputs.

4\. Add more machine learning experiments.

5\. Improve error handling and API monitoring.

6\. Add automated data updates.

7\. Improve mobile responsiveness.



\# 12. Disclaimer



This project is developed for educational, analytical, and demonstration purposes only.



The statistical analysis and machine learning outputs should not be used for medical diagnosis, treatment, or clinical decision-making.



---



\# Developer



\*\*TARIQ KK\*\*



COVID-19 Analytics Portal  

2026

