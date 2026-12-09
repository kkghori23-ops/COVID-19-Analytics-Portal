# ============================================================
# COVID-19 DATA EXPLORATORY DATA ANALYSIS (EDA)
# Beginner-friendly Streamlit Dashboard
# ============================================================

# STEP 1: Import the libraries
import os
import shutil
import pandas as pd
import streamlit as st
import plotly.express as px

# STEP 2: Configure the Streamlit page
st.set_page_config(
    page_title="COVID-19 Data Analytics Dashboard",
    page_icon="🦠",
    layout="wide"
)

# STEP 3: Add a professional page heading
st.markdown(
    """
    <div style="background: linear-gradient(120deg, #102a43, #176b87);
                padding: 28px; border-radius: 14px; text-align: center;">
        <h1 style="color: white; margin-bottom: 5px;">
            🦠 COVID-19 DATA ANALYTICS
        </h1>
        <p style="color: #d9f3ff; margin: 0;">
            Exploratory Data Analysis • Trends • Country Comparison
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
st.write("")

# STEP 4: Define file locations and the dataset source
DATA_FOLDER = "data"
ORIGINAL_FILE = os.path.join(DATA_FOLDER, "covid_original.csv")
WORKING_FILE = os.path.join(DATA_FOLDER, "covid_working.csv")

# Our World in Data public COVID-19 dataset.
# You can replace this URL if your teacher provides another dataset.
DATA_URL = "https://covid.ourworldindata.org/data/owid-covid-data.csv"

os.makedirs(DATA_FOLDER, exist_ok=True)

# STEP 5: Download the dataset only if the original file is not present
@st.cache_data(show_spinner=False)
def download_dataset():
    if not os.path.exists(ORIGINAL_FILE):
        try:
            data_from_web = pd.read_csv(DATA_URL)
            data_from_web.to_csv(ORIGINAL_FILE, index=False)
        except Exception as error:
            return None, str(error)

    return pd.read_csv(ORIGINAL_FILE), None

# STEP 6: Load data and show a helpful error if loading fails
with st.spinner("Loading COVID-19 dataset..."):
    original_df, download_error = download_dataset()

if original_df is None:
    st.error("The dataset could not be downloaded.")
    st.write("Check your internet connection, or place your dataset at:")
    st.code(ORIGINAL_FILE)
    st.write("Then restart the app.")
    st.exception(Exception(download_error))
    st.stop()

# STEP 7: Create a separate working copy.
# All cleaning will happen on this copy, never on the original.
shutil.copy2(ORIGINAL_FILE, WORKING_FILE)
df = pd.read_csv(WORKING_FILE)

# STEP 8: Standardize column names
df.columns = df.columns.str.strip().str.lower()

# STEP 9: Identify important columns safely
# Different COVID datasets may use different column names.
column_options = {
    "country": ["location", "country", "country_name"],
    "date": ["date", "report_date"],
    "cases": ["total_cases", "confirmed", "confirmed_cases"],
    "new_cases": ["new_cases", "daily_cases"],
    "deaths": ["total_deaths", "deaths"],
    "new_deaths": ["new_deaths", "daily_deaths"],
    "recovered": ["total_recovered", "recovered", "recoveries"],
    "population": ["population"]
}

def find_column(possible_names, columns):
    """Return the first matching column name, or None."""
    for name in possible_names:
        if name in columns:
            return name
    return None

country_col = find_column(column_options["country"], df.columns)
date_col = find_column(column_options["date"], df.columns)
cases_col = find_column(column_options["cases"], df.columns)
new_cases_col = find_column(column_options["new_cases"], df.columns)
deaths_col = find_column(column_options["deaths"], df.columns)
new_deaths_col = find_column(column_options["new_deaths"], df.columns)
recovered_col = find_column(column_options["recovered"], df.columns)
population_col = find_column(column_options["population"], df.columns)

# STEP 10: Check whether the essential columns exist
if country_col is None or date_col is None:
    st.error(
        "This dataset must contain a country/location column and a date column. "
        "Please check the CSV file or use the recommended dataset."
    )
    st.stop()

# STEP 11: Explore the original dataset
st.subheader("1. Dataset Overview")
col_a, col_b, col_c = st.columns(3)
col_a.metric("Total rows", f"{len(df):,}")
col_b.metric("Total columns", f"{len(df.columns):,}")
col_c.metric("Countries / locations", f"{df[country_col].nunique():,}")

with st.expander("View first 10 rows"):
    st.dataframe(df.head(10), use_container_width=True)

with st.expander("View dataset information"):
    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [str(dtype) for dtype in df.dtypes],
        "Missing Values": [int(value) for value in df.isnull().sum()]
    })
    st.dataframe(info_df, use_container_width=True)

# STEP 12: Data cleaning on the working copy
st.subheader("2. Data Cleaning")

# Convert date values into Python date format.
df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

# Convert numeric analysis columns into numbers.
numeric_columns = [
    cases_col, new_cases_col, deaths_col, new_deaths_col,
    recovered_col, population_col
]
for column in numeric_columns:
    if column is not None:
        df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove exact duplicate rows.
duplicates_before = int(df.duplicated().sum())
df = df.drop_duplicates()

# Remove rows where country or date is missing.
rows_before = len(df)
df = df.dropna(subset=[country_col, date_col])
rows_removed = rows_before - len(df)

# Sort records for easier time-series analysis.
df = df.sort_values([country_col, date_col])

# Fill missing numeric values with zero for the selected analysis fields.
# This is a simple classroom treatment, not a claim that missing data means zero.
for column in numeric_columns:
    if column is not None:
        df[column] = df[column].fillna(0)

# Save the cleaned working copy.
df.to_csv(WORKING_FILE, index=False)

clean_a, clean_b, clean_c = st.columns(3)
clean_a.metric("Duplicate rows removed", f"{duplicates_before:,}")
clean_b.metric("Rows removed (missing country/date)", f"{rows_removed:,}")
clean_c.metric("Rows after cleaning", f"{len(df):,}")
st.caption("The original CSV remains unchanged. Cleaning is saved only to covid_working.csv.")

# STEP 13: Sidebar filters
st.sidebar.title("Dashboard Filters")
countries = sorted(df[country_col].dropna().unique().tolist())
default_countries = countries[:min(10, len(countries))]
selected_countries = st.sidebar.multiselect(
    "Select countries / locations",
    options=countries,
    default=default_countries
)

min_date = df[date_col].min().date()
max_date = df[date_col].max().date()
date_range = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = df[
    (df[date_col].dt.date >= start_date) &
    (df[date_col].dt.date <= end_date)
].copy()

if selected_countries:
    filtered = filtered[filtered[country_col].isin(selected_countries)]

if filtered.empty:
    st.warning("No records match the selected filters. Choose another country or date range.")
    st.stop()

# STEP 14: Create dashboard navigation tabs
overview_tab, cases_tab, country_tab, trends_tab, explorer_tab = st.tabs([
    "📊 Overview",
    "🦠 Cases & Deaths",
    "🌍 Country Analysis",
    "📈 Trends & Correlation",
    "📁 Data Explorer"
])

# STEP 15: Overview section
with overview_tab:
    st.subheader("COVID-19 at a Glance")

    total_cases = filtered[cases_col].max() if cases_col else None
    total_deaths = filtered[deaths_col].max() if deaths_col else None
    total_recovered = filtered[recovered_col].max() if recovered_col else None

    metric_cols = st.columns(3)
    metric_cols[0].metric(
        "Highest reported total cases",
        f"{total_cases:,.0f}" if total_cases is not None else "Not available"
    )
    metric_cols[1].metric(
        "Highest reported total deaths",
        f"{total_deaths:,.0f}" if total_deaths is not None else "Not available"
    )
    metric_cols[2].metric(
        "Highest reported recoveries",
        f"{total_recovered:,.0f}" if total_recovered is not None else "Not available"
    )

    st.info(
        "Metrics above show the highest cumulative value in the filtered records. "
        "They are not the sum of country totals."
    )

    if cases_col:
        latest = filtered.sort_values(date_col).groupby(country_col).tail(1)
        top_cases = latest.nlargest(10, cases_col)
        fig = px.bar(
            top_cases.sort_values(cases_col),
            x=cases_col, y=country_col, orientation="h",
            title="Top 10 Selected Locations by Latest Total Cases",
            labels={cases_col: "Total cases", country_col: "Country / location"},
            color=cases_col, color_continuous_scale="Teal"
        )
        st.plotly_chart(fig, use_container_width=True)

# STEP 16: Cases and deaths analysis
with cases_tab:
    st.subheader("Confirmed Cases and Deaths")

    if cases_col:
        fig_cases = px.line(
            filtered, x=date_col, y=cases_col, color=country_col,
            title="Total Confirmed COVID-19 Cases Over Time"
        )
        st.plotly_chart(fig_cases, use_container_width=True)
    else:
        st.warning("A total cases column was not found in this dataset.")

    if deaths_col:
        fig_deaths = px.line(
            filtered, x=date_col, y=deaths_col, color=country_col,
            title="Total COVID-19 Deaths Over Time"
        )
        st.plotly_chart(fig_deaths, use_container_width=True)
    else:
        st.warning("A total deaths column was not found in this dataset.")

    if recovered_col:
        fig_recovered = px.line(
            filtered, x=date_col, y=recovered_col, color=country_col,
            title="Reported Recoveries Over Time"
        )
        st.plotly_chart(fig_recovered, use_container_width=True)
    else:
        st.warning(
            "This dataset does not contain a recovery column. "
            "Recoveries cannot be analyzed unless your teacher's CSV includes that information."
        )

# STEP 17: Country-level comparison
with country_tab:
    st.subheader("Country-wise Comparison")
    latest_rows = filtered.sort_values(date_col).groupby(country_col).tail(1)

    comparison_columns = [country_col]
    for column in [cases_col, deaths_col, recovered_col]:
        if column is not None:
            comparison_columns.append(column)

    st.dataframe(
        latest_rows[comparison_columns].sort_values(
            cases_col, ascending=False
        ) if cases_col else latest_rows[comparison_columns],
        use_container_width=True
    )

    if cases_col and deaths_col:
        scatter = px.scatter(
            latest_rows, x=cases_col, y=deaths_col,
            hover_name=country_col, size=population_col if population_col else None,
            title="Relationship Between Total Cases and Total Deaths",
            labels={cases_col: "Total cases", deaths_col: "Total deaths"}
        )
        st.plotly_chart(scatter, use_container_width=True)

# STEP 18: Trends and correlation
with trends_tab:
    st.subheader("Trends & Correlation")

    if cases_col and deaths_col:
        correlation = filtered[[cases_col, deaths_col]].corr().iloc[0, 1]
        st.metric("Correlation: cases vs deaths", f"{correlation:.3f}")
        st.caption(
            "Correlation ranges from -1 to +1. It describes association, "
            "not proof that one variable causes the other."
        )

        corr_columns = [
            col for col in [cases_col, deaths_col, new_cases_col, new_deaths_col,
                            recovered_col, population_col]
            if col is not None
        ]
        if len(corr_columns) >= 2:
            corr_matrix = filtered[corr_columns].corr()
            heatmap = px.imshow(
                corr_matrix, text_auto=True, aspect="auto",
                title="Correlation Heatmap",
                color_continuous_scale="RdBu", zmin=-1, zmax=1
            )
            st.plotly_chart(heatmap, use_container_width=True)

    # Optional 3D chart, included as an advanced visualization.
    if cases_col and deaths_col and population_col:
        st.subheader("3D Analytics")
        latest_3d = filtered.sort_values(date_col).groupby(country_col).tail(1)
        fig_3d = px.scatter_3d(
            latest_3d,
            x=cases_col, y=deaths_col, z=population_col,
            color=country_col, hover_name=country_col,
            title="3D Comparison: Cases, Deaths and Population"
        )
        st.plotly_chart(fig_3d, use_container_width=True)

# STEP 19: Data explorer
with explorer_tab:
    st.subheader("Explore the Working Dataset")
    st.write("Use the filters on the left to change the records displayed here.")
    st.dataframe(filtered, use_container_width=True)

    csv_data = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download filtered data as CSV",
        data=csv_data,
        file_name="covid_filtered_data.csv",
        mime="text/csv"
    )

# STEP 20: Automatically generate at least five observations
st.subheader("3. Key Insights from the Selected Data")

latest_all = df.sort_values(date_col).groupby(country_col).tail(1)
insights = []

if cases_col and not latest_all.empty:
    top_case_row = latest_all.loc[latest_all[cases_col].idxmax()]
    insights.append(
        f"{top_case_row[country_col]} has the highest latest reported total cases "
        f"({top_case_row[cases_col]:,.0f}) in this dataset."
    )

if deaths_col and not latest_all.empty:
    top_death_row = latest_all.loc[latest_all[deaths_col].idxmax()]
    insights.append(
        f"{top_death_row[country_col]} has the highest latest reported total deaths "
        f"({top_death_row[deaths_col]:,.0f}) in this dataset."
    )

if cases_col and deaths_col:
    corr_value = df[[cases_col, deaths_col]].corr().iloc[0, 1]
    insights.append(
        f"The correlation between total cases and total deaths is {corr_value:.3f}. "
        "This indicates an association, not causation."
    )

if date_col:
    insights.append(
        f"The dataset covers dates from {df[date_col].min().date()} "
        f"to {df[date_col].max().date()}."
    )

if recovered_col and not latest_all.empty:
    top_recovery_row = latest_all.loc[latest_all[recovered_col].idxmax()]
    insights.append(
        f"{top_recovery_row[country_col]} has the highest latest reported recoveries "
        f"({top_recovery_row[recovered_col]:,.0f}) in this dataset."
    )
else:
    insights.append(
        "Recovery information is not available in this dataset, so recovery comparisons "
        "require a dataset that includes a recovered/recoveries column."
    )

if population_col:
    insights.append(
        "Population is available, so country totals can also be compared with population "
        "to avoid relying only on raw totals."
    )

for number, insight in enumerate(insights[:6], start=1):
    st.write(f"**Insight {number}:** {insight}")

st.divider()
st.caption(
    "Academic note: COVID-19 figures depend on reporting practices and data coverage. "
    "Always mention the dataset source and its limitations in your assignment."
)
st.success("Dashboard loaded successfully. Your original dataset has been kept separate from the working copy.")
