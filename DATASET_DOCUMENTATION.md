\# COVID-19 Analytics Portal

\## Dataset Documentation



\## 1. Dataset Introduction



This project uses a COVID-19 patient dataset containing demographic information, medical conditions, and patient health status.



The dataset is used for data cleaning, exploratory data analysis (EDA), statistical analysis, data visualization, and machine learning experiments.



\### Dataset Information



| Property | Details |

|---|---|

| Dataset Name | COVID-19 Dataset |

| Dataset Author | Meir Nizri |

| Source | Kaggle |

| Original Columns | 21 |

| Original Records | 1,048,575 |

| Cleaned Records | 236,526 |



\*\*Dataset Source:\*\*  

https://www.kaggle.com/datasets/meirnizri/covid19-dataset



---



\## 2. Dataset Files



The project contains two main dataset files.



\### Original Dataset



\*\*File Name:\*\* `covid19.csv`



\*\*Location:\*\* `data/covid19.csv`



| Property | Value |

|---|---:|

| Rows | 1,048,575 |

| Columns | 21 |

| File Size | Approximately 58.45 MB |



This file contains the original COVID-19 patient records.



\### Cleaned Dataset



\*\*File Name:\*\* `covid19\_cleaned\_copy.csv`



\*\*Location:\*\* `data/covid19\_cleaned\_copy.csv`



| Property | Value |

|---|---:|

| Rows | 236,526 |

| Columns | 21 |

| File Size | Approximately 13 MB |

| Missing Values | 0 |

| Duplicate Rows | 0 |



The cleaned dataset is used for subsequent analysis and visualization.



---



\## 3. Dataset Columns



The original dataset contains 21 columns.



| No. | Column Name | Description |

|---:|---|---|

| 1 | USMER | Medical attention indicator |

| 2 | MEDICAL\_UNIT | Medical unit identifier |

| 3 | SEX | Patient sex |

| 4 | PATIENT\_TYPE | Patient care type |

| 5 | DATE\_DIED | Recorded death date or no-death indicator |

| 6 | INTUBED | Intubation status |

| 7 | PNEUMONIA | Pneumonia status |

| 8 | AGE | Patient age |

| 9 | PREGNANT | Pregnancy indicator |

| 10 | DIABETES | Diabetes status |

| 11 | COPD | Chronic obstructive pulmonary disease status |

| 12 | ASTHMA | Asthma status |

| 13 | INMSUPR | Immunosuppression status |

| 14 | HIPERTENSION | Hypertension status |

| 15 | OTHER\_DISEASE | Other disease indicator |

| 16 | CARDIOVASCULAR | Cardiovascular disease status |

| 17 | OBESITY | Obesity status |

| 18 | RENAL\_CHRONIC | Chronic renal disease status |

| 19 | TOBACCO | Tobacco-use indicator |

| 20 | CLASIFFICATION\_FINAL | COVID-19 classification |

| 21 | ICU | Intensive Care Unit status |



\*\*Note:\*\* The original column names are preserved from the source dataset, including their original spelling.



---



\## 4. Data Cleaning and Preprocessing



Data cleaning is an important step before performing analysis.



The project uses a cleaned dataset containing 236,526 records.



The data preparation process includes:



1\. Loading the original CSV file.

2\. Examining dataset structure.

3\. Identifying missing and invalid values.

4\. Removing unwanted records during cleaning.

5\. Preparing relevant columns for analysis.

6\. Saving the cleaned dataset.

7\. Verifying the final dataset.



\### Final Cleaning Verification



The cleaned dataset was checked using Pandas.



Results:



| Check | Result |

|---|---:|

| Total Records | 236,526 |

| Total Columns | 21 |

| Missing Values | 0 |

| Duplicate Rows | 0 |



---



\## 5. Data Analysis Areas



The dataset supports several analytical areas.



\### Demographic Analysis

\- Age distribution.

\- Gender distribution.

\- Patient demographics.



\### Medical Conditions Analysis

\- Diabetes.

\- Pneumonia.

\- Hypertension.

\- Obesity.

\- Asthma.

\- COPD.

\- Cardiovascular conditions.

\- Chronic renal disease.



\### Patient Status Analysis

\- Hospitalized patients.

\- Outpatients.

\- ICU status.

\- Intubation status.

\- Recorded deaths.



\### Machine Learning

Selected dataset features are used in an experimental classification model.



---



\## 6. Dataset Processing Summary



| Description | Records |

|---|---:|

| Original Dataset | 1,048,575 |

| Cleaned Dataset | 236,526 |

| Difference | 812,049 |



The cleaned dataset contains fewer records than the original dataset.



It has been verified to contain no missing values and no duplicate rows.



---



\## 7. Tools Used



| Tool | Purpose |

|---|---|

| Python | Programming |

| Pandas | Data loading and cleaning |

| NumPy | Numerical operations |

| Jupyter Notebook | Data analysis |

| Matplotlib | Visualization |

| Plotly | Interactive charts |

| Scikit-learn | Machine learning |



---



\## 8. Dataset Limitations



\- The dataset represents historical COVID-19 patient records.

\- Missing or invalid information in the original data may affect analysis.

\- Dataset patterns should not be treated as universal medical conclusions.

\- Machine learning predictions are experimental.

\- Results depend on the quality and characteristics of the available data.



---



\## 9. Disclaimer



This dataset is used for educational and analytical purposes.



The analysis and machine learning results are not intended for medical diagnosis, treatment, or clinical decision-making.



---



\## Developer



\*\*TARIQ KK\*\*



COVID-19 Analytics Portal  

2026

