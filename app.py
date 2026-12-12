
# ============================================================
# COVID-19 DATA ANALYTICS DASHBOARD
# Patient-Level Exploratory Data Analysis
# Developed using Python, Pandas, Streamlit and Plotly
# ============================================================

# STEP 1: Import Libraries

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# STEP 2: Configure Streamlit Page

st.set_page_config(
    page_title="COVID-19 Data Analytics",
    page_icon="🦠",
    layout="wide"
)


# STEP 3: Project and Dataset Paths

PROJECT_FOLDER = Path(__file__).resolve().parent

DATA_PATH = (
    PROJECT_FOLDER
    / "data"
    / "covid19_cleaned_copy.csv"
)


# STEP 4: Load Dataset

@st.cache_data
def load_dataset():

    df = pd.read_csv(DATA_PATH)

    return df


try:

    df = load_dataset()

except FileNotFoundError:

    st.error("COVID-19 dataset not found!")

    st.write("Expected location:")

    st.code(str(DATA_PATH))

    st.stop()

except Exception as error:

    st.error("Dataset loading failed.")

    st.exception(error)

    st.stop()


# STEP 5: Data Preparation

df.columns = df.columns.str.strip()

# Death Status

df["DEATH_STATUS"] = df["DATE_DIED"].apply(
    lambda x: "Death Recorded"
    if str(x).strip() != "9999-99-99"
    else "No Death Recorded"
)

# Age Groups

df["AGE_GROUP"] = pd.cut(
    df["AGE"],
    bins=[-1, 18, 30, 45, 60, 120],
    labels=["0-18", "19-30", "31-45", "46-60", "60+"]
)

# Gender Mapping

df["GENDER"] = df["SEX"].map({
    1: "Female",
    2: "Male"
})

# Patient Type Mapping

df["PATIENT_CATEGORY"] = df["PATIENT_TYPE"].map({
    1: "Outpatient",
    2: "Hospitalized"
})


# STEP 6: Dashboard Header

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg,#102a43,#176b87);
        padding: 28px;
        border-radius: 14px;
        text-align: center;
    ">
        <h1 style="color:white;">
            🦠 COVID-19 DATA ANALYTICS
        </h1>
        <p style="color:#d9f3ff;">
            Patient Statistics • Exploratory Data Analysis • Insights
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")


# STEP 7: Sidebar Filters

st.sidebar.title("Dashboard Filters")

gender_options = ["All"] + sorted(
    df["GENDER"].dropna().unique().tolist()
)

selected_gender = st.sidebar.selectbox(
    "Select Gender",
    gender_options
)

patient_options = ["All"] + sorted(
    df["PATIENT_CATEGORY"].dropna().unique().tolist()
)

selected_patient = st.sidebar.selectbox(
    "Select Patient Type",
    patient_options
)


# STEP 8: Apply Filters

filtered_df = df.copy()

if selected_gender != "All":

    filtered_df = filtered_df[
        filtered_df["GENDER"] == selected_gender
    ]

if selected_patient != "All":

    filtered_df = filtered_df[
        filtered_df["PATIENT_CATEGORY"] == selected_patient
    ]


# STEP 9: Dashboard KPIs

st.header("📊 COVID-19 Overview")

total_patients = len(filtered_df)

total_deaths = (
    filtered_df["DEATH_STATUS"] == "Death Recorded"
).sum()

male_patients = (
    filtered_df["GENDER"] == "Male"
).sum()

female_patients = (
    filtered_df["GENDER"] == "Female"
).sum()

hospitalized = (
    filtered_df["PATIENT_CATEGORY"] == "Hospitalized"
).sum()

outpatients = (
    filtered_df["PATIENT_CATEGORY"] == "Outpatient"
).sum()


col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Patients",
    f"{total_patients:,}"
)

col2.metric(
    "Deaths Recorded",
    f"{total_deaths:,}"
)

col3.metric(
    "Male Patients",
    f"{male_patients:,}"
)


col4, col5, col6 = st.columns(3)

col4.metric(
    "Female Patients",
    f"{female_patients:,}"
)

col5.metric(
    "Hospitalized",
    f"{hospitalized:,}"
)

col6.metric(
    "Outpatients",
    f"{outpatients:,}"
)


st.divider()


# STEP 10: Gender Analysis

st.header("👥 Gender Analysis")

gender_df = (
    filtered_df["GENDER"]
    .value_counts()
    .reset_index()
)

gender_df.columns = ["Gender", "Patients"]

fig_gender = px.pie(
    gender_df,
    names="Gender",
    values="Patients",
    title="Male vs Female Patients",
    hole=0.4
)

st.plotly_chart(
    fig_gender,
    use_container_width=True
)


# STEP 11: Age Group Analysis

st.header("📈 Age Group Analysis")

age_df = (
    filtered_df["AGE_GROUP"]
    .value_counts()
    .sort_index()
    .reset_index()
)

age_df.columns = ["Age Group", "Patients"]

fig_age = px.bar(
    age_df,
    x="Age Group",
    y="Patients",
    title="Patients by Age Group",
    text_auto=True
)

st.plotly_chart(
    fig_age,
    use_container_width=True
)


# STEP 12: Death Analysis

st.header("⚕️ Death Analysis")

death_df = (
    filtered_df["DEATH_STATUS"]
    .value_counts()
    .reset_index()
)

death_df.columns = ["Death Status", "Patients"]

fig_death = px.bar(
    death_df,
    x="Death Status",
    y="Patients",
    color="Death Status",
    title="Death vs Survival Records",
    text_auto=True
)

st.plotly_chart(
    fig_death,
    use_container_width=True
)


# STEP 13: Patient Type Analysis

st.header("🏥 Patient Type Analysis")

patient_df = (
    filtered_df["PATIENT_CATEGORY"]
    .value_counts()
    .reset_index()
)

patient_df.columns = ["Patient Type", "Patients"]

fig_patient = px.pie(
    patient_df,
    names="Patient Type",
    values="Patients",
    title="Hospitalized vs Outpatients"
)

st.plotly_chart(
    fig_patient,
    use_container_width=True
)


# STEP 14: Medical Conditions Analysis

st.header("🩺 Medical Conditions Analysis")

conditions = {
    "Pneumonia": "PNEUMONIA",
    "Diabetes": "DIABETES",
    "Hypertension": "HIPERTENSION",
    "Obesity": "OBESITY",
    "Asthma": "ASTHMA",
    "COPD": "COPD",
    "Cardiovascular": "CARDIOVASCULAR",
    "Chronic Renal": "RENAL_CHRONIC"
}

condition_results = []

for name, column in conditions.items():

    positive = (filtered_df[column] == 1).sum()

    condition_results.append({
        "Medical Condition": name,
        "Patients": positive
    })


condition_df = pd.DataFrame(condition_results)

fig_conditions = px.bar(
    condition_df,
    x="Medical Condition",
    y="Patients",
    title="Patients with Medical Conditions",
    text_auto=True
)

st.plotly_chart(
    fig_conditions,
    use_container_width=True
)


# STEP 15: ICU Analysis

st.header("🏨 ICU Analysis")

icu_positive = (
    filtered_df["ICU"] == 1
).sum()

icu_negative = (
    filtered_df["ICU"] == 2
).sum()

col1, col2 = st.columns(2)

col1.metric(
    "ICU Positive Records",
    f"{icu_positive:,}"
)

col2.metric(
    "ICU Negative Records",
    f"{icu_negative:,}"
)


# STEP 16: Pneumonia Analysis

st.header("🫁 Pneumonia Analysis")

pneumonia_positive = (
    filtered_df["PNEUMONIA"] == 1
).sum()

pneumonia_negative = (
    filtered_df["PNEUMONIA"] == 2
).sum()

col1, col2 = st.columns(2)

col1.metric(
    "Pneumonia Positive",
    f"{pneumonia_positive:,}"
)

col2.metric(
    "Pneumonia Negative",
    f"{pneumonia_negative:,}"
)


# STEP 17: Dataset Preview

st.header("📋 Dataset Preview")

st.write(
    "Dataset Shape:",
    filtered_df.shape
)

st.dataframe(
    filtered_df.head(100),
    use_container_width=True
)


# STEP 18: Download Filtered Dataset

st.header("📥 Download Dataset")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered COVID-19 Dataset",
    data=csv_data,
    file_name="covid19_filtered_dataset.csv",
    mime="text/csv"
)


# STEP 19: Footer

st.divider()

st.markdown(
    """
    <div style="text-align:center;">
        <p>
            COVID-19 Data Analytics Dashboard
        </p>
        <p>
            Developed using Python, Pandas, Streamlit and Plotly
        </p>
        <p>
            © 2026 | TARIQ KK
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
