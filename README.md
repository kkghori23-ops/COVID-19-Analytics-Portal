# COVID-19 EDA Project (Beginner to Advanced)

## Project files
- `app.py` — complete Streamlit dashboard code with numbered steps and comments.
- `requirements.txt` — Python libraries required for the project.
- `data/covid_original.csv` — created automatically from the public dataset the first time the app runs.
- `data/covid_working.csv` — a separate copy used for cleaning and analysis.

## Step 1: Install Python
Install Python 3.10 or newer. During Windows installation, tick **Add Python to PATH**.

## Step 2: Open the project folder
Open this folder in VS Code. Open Terminal > New Terminal.

## Step 3: Install the libraries
Run:
```bash
python -m pip install -r requirements.txt
```

## Step 4: Run the dashboard
Run:
```bash
streamlit run app.py
```
The dashboard should open in your browser. Keep the terminal running while using it.

## Step 5: Understand the original and working files
On the first run, the app downloads the Our World in Data COVID-19 CSV into `data/covid_original.csv`.
It then copies that file to `data/covid_working.csv`. Cleaning is applied to the working copy only.
Do not edit `covid_original.csv`.

## Step 6: If your teacher gives you a different CSV
Copy the teacher's CSV into the `data` folder and name it `covid_original.csv`. Then stop and restart Streamlit.
The code can recognize common column names, but the file must contain a country/location column and a date column.
If your teacher's file uses different column names, update the `column_options` dictionary near Step 9 in `app.py`.

## Important note about recoveries
The Our World in Data dataset does not consistently provide a recovered-cases column. The dashboard checks whether a recovery column exists. If it does not, the dashboard clearly tells you that recoveries cannot be analyzed from that file. If your assignment dataset includes `recovered`, `total_recovered`, or `recoveries`, the dashboard will use it.

## What the project demonstrates
1. Loading and understanding a CSV dataset.
2. Checking rows, columns, data types and missing values.
3. Creating an untouched original file and a working copy.
4. Removing exact duplicate rows.
5. Handling missing values in numeric analysis columns.
6. Analyzing confirmed cases, deaths and recoveries when available.
7. Creating interactive charts and country comparisons.
8. Examining correlation without claiming causation.
9. Writing data-driven insights.
10. Building an interactive dashboard with Streamlit.

## Before submission
- Run the app and check that it opens.
- Keep `app.py`, `requirements.txt`, and the `data` folder together.
- Include your teacher's dataset if required.
- Take screenshots of the dashboard sections.
- In your written report, mention the dataset source, date coverage, cleaning choices, five or more insights, and limitations.
