# ================================================================
# COVID-19 DATASET: EXPLORATORY DATA ANALYSIS (EDA)
# Beginner-friendly project with comments on every important step.
#
# IMPORTANT:
# 1. The original covid19.csv file is NEVER changed.
# 2. All cleaning and analysis are performed on a separate copy.
# 3. This dataset does NOT contain a recovery-status column.
#    Therefore, recoveries cannot be calculated reliably from it.
# ================================================================

# STEP 1: Import the libraries we need.
import os
import pandas as pd
import matplotlib.pyplot as plt

# STEP 2: Set the file and output folder paths.
# Keep covid19.csv in the same folder as this Python script.
INPUT_FILE = "covid19.csv"
OUTPUT_FOLDER = "covid_eda_output"

# STEP 3: Create an output folder if it does not already exist.
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# STEP 4: Read the original CSV file.
# read_csv loads the data into a pandas DataFrame.
original_df = pd.read_csv(INPUT_FILE)

# STEP 5: Make a separate working copy.
# All future changes are made to this copy, not original_df.
df = original_df.copy(deep=True)

# STEP 6: Display the basic structure of the original dataset.
print("\n========== DATASET OVERVIEW ==========")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst five rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)
print("\nOriginal missing values:")
print(df.isnull().sum())

# STEP 7: Understand special codes used in this dataset.
# In many columns, 97, 98 and 99 mean unknown/not applicable.
# They are not normal measurements, so we convert them to missing values.
# We do this only in the working copy.
sentinel_columns = [
    "INTUBED", "PNEUMONIA", "PREGNANT", "DIABETES", "COPD",
    "ASTHMA", "INMSUPR", "HIPERTENSION", "OTHER_DISEASE",
    "CARDIOVASCULAR", "OBESITY", "RENAL_CHRONIC", "TOBACCO", "ICU"
]

for column in sentinel_columns:
    if column in df.columns:
        df[column] = df[column].replace([97, 98, 99], pd.NA)

# STEP 8: Convert the death-date column into a useful format.
# "9999-99-99" means that no death date was recorded (patient is treated
# as not recorded as deceased in this dataset).
# We keep a separate Boolean column so the original date text is retained.
df["DIED"] = df["DATE_DIED"].ne("9999-99-99")

# Parse real death dates. Invalid placeholder dates become NaT.
df["DATE_DIED_PARSED"] = pd.to_datetime(
    df["DATE_DIED"].where(df["DIED"]),
    dayfirst=True,
    errors="coerce"
)

# STEP 9: Create analysis groups.
# In this dataset, classification values 1, 2 and 3 are COVID-positive
# categories. We combine them as confirmed cases for this assignment.
df["CONFIRMED_CASE"] = df["CLASIFFICATION_FINAL"].isin([1, 2, 3])

# Death among confirmed cases means both conditions are true.
df["CONFIRMED_DEATH"] = df["CONFIRMED_CASE"] & df["DIED"]

# STEP 10: Report missing values after special-code cleaning.
missing_after_cleaning = df.isnull().sum()

# STEP 11: Calculate the main totals.
total_records = len(df)
confirmed_cases = int(df["CONFIRMED_CASE"].sum())
all_recorded_deaths = int(df["DIED"].sum())
confirmed_deaths = int(df["CONFIRMED_DEATH"].sum())

# This rate is confirmed deaths divided by confirmed cases.
if confirmed_cases > 0:
    confirmed_case_death_percent = confirmed_deaths / confirmed_cases * 100
else:
    confirmed_case_death_percent = 0

# Recoveries are not represented by a dedicated column/status in this file.
recovery_result = (
    "Not available: this dataset has no recovery-status field. "
    "Do not treat patients without a death date as recovered."
)

# STEP 12: Calculate age information for confirmed cases.
confirmed_age = df.loc[df["CONFIRMED_CASE"], "AGE"].dropna()
average_age = confirmed_age.mean()
median_age = confirmed_age.median()

# STEP 13: Calculate sex counts for confirmed cases.
sex_counts = df.loc[df["CONFIRMED_CASE"], "SEX"].value_counts().sort_index()

# Dataset code: SEX 1 and 2 are category codes; labels are not assumed here.
# This avoids assigning labels without a supplied data dictionary.

# STEP 14: Calculate hospital admission counts.
# PATIENT_TYPE = 1 means outpatient; 2 means hospitalized in this dataset.
confirmed_hospitalized = int(
    (df["CONFIRMED_CASE"] & df["PATIENT_TYPE"].eq(2)).sum()
)
confirmed_outpatient = int(
    (df["CONFIRMED_CASE"] & df["PATIENT_TYPE"].eq(1)).sum()
)

# STEP 15: Calculate selected health-condition counts.
health_columns = [
    "PNEUMONIA", "DIABETES", "COPD", "ASTHMA", "HIPERTENSION",
    "OBESITY", "CARDIOVASCULAR", "RENAL_CHRONIC", "TOBACCO"
]

health_yes_counts = {}
for column in health_columns:
    if column in df.columns:
        # Value 1 indicates "yes" for these coded variables.
        health_yes_counts[column] = int(
            (df["CONFIRMED_CASE"] & df[column].eq(1)).sum()
        )

# STEP 16: Create visualizations and save them as PNG files.
# Every chart is based on the working copy.
plt.figure(figsize=(8, 5))
plt.bar(["Confirmed", "Not confirmed"], [
    confirmed_cases, total_records - confirmed_cases
])
plt.title("COVID-19: Confirmed vs Other Records")
plt.ylabel("Number of records")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "01_confirmed_vs_other.png"), dpi=150)
plt.close()

# Chart 2: deaths among confirmed cases.
plt.figure(figsize=(8, 5))
plt.bar(["Confirmed deaths", "Confirmed cases without death date"], [
    confirmed_deaths, confirmed_cases - confirmed_deaths
])
plt.title("Deaths Among Confirmed COVID-19 Cases")
plt.ylabel("Number of records")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "02_confirmed_deaths.png"), dpi=150)
plt.close()

# Chart 3: age distribution among confirmed cases.
plt.figure(figsize=(8, 5))
plt.hist(confirmed_age, bins=30, edgecolor="black")
plt.title("Age Distribution of Confirmed Cases")
plt.xlabel("Age")
plt.ylabel("Number of records")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "03_age_distribution.png"), dpi=150)
plt.close()

# Chart 4: confirmed cases by patient type.
plt.figure(figsize=(8, 5))
plt.bar(["Outpatient (1)", "Hospitalized (2)"], [
    confirmed_outpatient, confirmed_hospitalized
])
plt.title("Confirmed Cases by Patient Type")
plt.ylabel("Number of records")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "04_patient_type.png"), dpi=150)
plt.close()

# Chart 5: health conditions among confirmed cases.
plt.figure(figsize=(10, 6))
plt.bar(health_yes_counts.keys(), health_yes_counts.values())
plt.title("Reported Health Conditions in Confirmed Cases")
plt.xlabel("Health condition (dataset column)")
plt.ylabel("Number of records coded Yes (1)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "05_health_conditions.png"), dpi=150)
plt.close()

# STEP 17: Create at least five insights from the calculated results.
insights = []
insights.append(
    f"The dataset contains {total_records:,} records and "
    f"{original_df.shape[1]} columns in the original dataset."
)
insights.append(
    f"There are {confirmed_cases:,} confirmed cases "
    f"(classification values 1, 2 or 3)."
)
insights.append(
    f"There are {confirmed_deaths:,} recorded deaths among confirmed cases. "
    f"The confirmed-case death proportion in this dataset is "
    f"{confirmed_case_death_percent:.2f}%."
)
insights.append(
    f"The average age among confirmed cases is {average_age:.1f} years "
    f"and the median age is {median_age:.1f} years."
)
insights.append(
    f"Among confirmed cases, {confirmed_hospitalized:,} are coded as "
    f"hospitalized and {confirmed_outpatient:,} as outpatient."
)
insights.append(
    "The dataset includes coded health-condition fields such as pneumonia, "
    "diabetes, hypertension and obesity; their counts are shown in chart 5."
)
insights.append(
    "Recovery totals cannot be determined because there is no recovery-status "
    "column. A missing death date does not prove that a patient recovered."
)

# STEP 18: Save a cleaned copy of the dataset.
# The original input file remains unchanged.
cleaned_file = os.path.join(OUTPUT_FOLDER, "covid19_cleaned_copy.csv")
df.to_csv(cleaned_file, index=False)

# STEP 19: Write the final report to a text file.
report_file = os.path.join(OUTPUT_FOLDER, "COVID_EDA_Final_Report.txt")
with open(report_file, "w", encoding="utf-8") as report:
    report.write("COVID-19 DATASET - EXPLORATORY DATA ANALYSIS REPORT\n")
    report.write("=" * 60 + "\n\n")
    report.write("DATASET OVERVIEW\n")
    report.write(f"Total records: {total_records:,}\n")
    report.write(f"Original columns: {original_df.shape[1]}\n")
    report.write(f"Confirmed cases: {confirmed_cases:,}\n")
    report.write(f"All records with a death date: {all_recorded_deaths:,}\n")
    report.write(f"Confirmed cases with a death date: {confirmed_deaths:,}\n")
    report.write(
        f"Confirmed-case death proportion: {confirmed_case_death_percent:.2f}%\n"
    )
    report.write(f"Average confirmed-case age: {average_age:.2f}\n")
    report.write(f"Median confirmed-case age: {median_age:.2f}\n")
    report.write(
        f"Confirmed hospitalized: {confirmed_hospitalized:,}\n"
    )
    report.write(f"Confirmed outpatient: {confirmed_outpatient:,}\n\n")
    report.write("RECOVERIES\n")
    report.write(recovery_result + "\n\n")
    report.write("MISSING VALUES AFTER CLEANING\n")
    report.write(missing_after_cleaning.to_string() + "\n\n")
    report.write("HEALTH CONDITION COUNTS (YES = 1, CONFIRMED CASES)\n")
    for condition, count in health_yes_counts.items():
        report.write(f"{condition}: {count:,}\n")
    report.write("\nFIVE OR MORE INSIGHTS\n")
    for number, insight in enumerate(insights, start=1):
        report.write(f"{number}. {insight}\n")
    report.write("\nFILES CREATED\n")
    report.write(f"Cleaned copy: {cleaned_file}\n")
    report.write("Charts: 01_confirmed_vs_other.png through 05_health_conditions.png\n")
    report.write("\nIMPORTANT NOTE\n")
    report.write(
        "The original CSV was read only. All cleaning was performed on a copy.\n"
    )

# STEP 20: Print a short summary in the Python output window.
print("\n========== FINAL SUMMARY ==========")
print("Total records:", f"{total_records:,}")
print("Confirmed cases:", f"{confirmed_cases:,}")
print("Confirmed deaths:", f"{confirmed_deaths:,}")
print("Confirmed-case death proportion:", f"{confirmed_case_death_percent:.2f}%")
print("Average age of confirmed cases:", f"{average_age:.1f}")
print("\nINSIGHTS:")
for number, insight in enumerate(insights, start=1):
    print(f"{number}. {insight}")

print("\nOriginal file was NOT modified.")
print("Cleaned copy and final report saved in:", OUTPUT_FOLDER)
print("Run completed successfully!")
