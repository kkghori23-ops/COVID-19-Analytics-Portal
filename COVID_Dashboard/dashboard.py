# Step 1: Import Required Libraries

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt
import os

print("All Libraries Imported Successfully!")

# https://covid-analytics-dashboard.streamlit.app
# Is link ko share karne par doosre log bhi dashboard dekh sakenge.

# 3. Ctrl + S press karke file save karein.
# In Libraries ka Kaam
# Library	Purpose
# Streamlit	Dashboard webpage banana
# Pandas	Dataset handle karna
# NumPy	Mathematical calculations
# Plotly	Interactive charts banana
# Matplotlib	Graphs banana
# OS	Files aur folders manage karna

# Step 2: Configure Dashboard Page

st.set_page_config(
    page_title="COVID-19 Analytics Dashboard",
    page_icon="🦠",
    layout="wide"
)

# Sidebar Navigation

st.sidebar.title("COVID-19 Dashboard")

st.sidebar.write(
    "Explore different sections of the dashboard."
)

selected_section = st.sidebar.radio(
    "Navigate to Section",
    [
        "Overview",
        "Age Analysis",
        "Gender Analysis",
        "Death Analysis",
        "Health Conditions",
        "Machine Learning",
        "Dataset Quality"
    ],
    key="dashboard_navigation"
)

st.sidebar.divider()

st.sidebar.info(
    "COVID-19 Data Analytics Project"
)

st.sidebar.write(
    f"Selected Section: {selected_section}"
)



# selected_section


print("Dashboard Page Configured Successfully!")


# Code Explanation
# - page_title – Browser tab mein dashboard ka naam show karega.
# - page_icon – Browser tab mein icon show karega.
# - layout="wide" – Dashboard ko full screen width dega.

# Step 2: Configure Dashboard Page

# st.set_page_config(
#     page_title="COVID-19 Analytics Dashboard",
#     page_icon="🦠",
#     layout="wide"
# )

# print("Dashboard Page Configured Successfully!")



# Code Explanation
# - page_title – Browser tab mein dashboard ka naam show karega.
# - page_icon – Browser tab mein icon show karega.
# - layout="wide" – Dashboard ko full screen width dega.








# # Step 3: Dashboard Main Heading

# st.markdown(
#     """
#     <h1 style='text-align: center; color: #1F4E79;'>
#         COVID-19 Data Analytics Dashboard
#     </h1>
#     """,
#     unsafe_allow_html=True
# )

# st.markdown(
#     "<h4 style='text-align: center;'>"
#     "Exploratory Data Analysis & Machine Learning"
#     "</h4>",
#     unsafe_allow_html=True
# )

# st.divider()


# Code Explanation
# - st.markdown() – Dashboard par heading show karta hai.
# - text-align: center – Heading ko center mein rakhta hai.
# - color – Heading ka colour set karta hai.
# - st.divider() – Heading ke neeche line banata hai.

# Step 4: Overview Navigation

if selected_section == "Overview":

    # Dashboard Main Heading

    st.markdown(
        """
        <h1 style='text-align: center; color: #1F4E79;'>
            COVID-19 Data Analytics Dashboard
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "<h4 style='text-align: center;'>"
        "Exploratory Data Analysis & Machine Learning"
        "</h4>",
        unsafe_allow_html=True
    )

    st.divider()






# Step 4: Load COVID-19 Dataset

from pathlib import Path

# Get project folder location
project_folder = Path(__file__).resolve().parent.parent

# Dataset path
data_path = project_folder / "data" / "covid19_cleaned_copy.csv"

# Load dataset
# try:
#     df = pd.read_csv(data_path)

#     st.success("COVID-19 Dataset Loaded Successfully!")

#     st.write("Dataset Shape:", df.shape)

# except FileNotFoundError:
#     st.error("Dataset file not found. Please check the file path.")
    
    
# try:
#     df = pd.read_csv(data_path)

#     # Create Death Status Column
#     df["DEATH_STATUS"] = df["DATE_DIED"].apply(
#         lambda x: "Death Recorded" if x != "9999-99-99"
#         else "No Death Recorded"
#     )

#     st.success("COVID-19 Dataset Loaded Successfully!")
#     st.write("Dataset Shape:", df.shape)

# except FileNotFoundError:
#     st.error("Dataset file not found. Please check the file path.") 


try:
    df = pd.read_csv(data_path)

    # Create Death Status Column
    df["DEATH_STATUS"] = df["DATE_DIED"].apply(
        lambda x: "Death Recorded" if x != "9999-99-99"
        else "No Death Recorded"
    )

    # Create Age Group Column
    df["AGE_GROUP"] = pd.cut(
        df["AGE"],
        bins=[-1, 18, 30, 45, 60, 120],
        labels=["0-18", "19-30", "31-45", "46-60", "60+"]
    )

    st.success("COVID-19 Dataset Loaded Successfully!")
    st.write("Dataset Shape:", df.shape)

except FileNotFoundError:
    st.error("Dataset file not found. Please check the file path.")

    
    
# Code Explanation
# - Path() – Project folder ka location find karta hai.
# - data_path – Dataset ka exact path set karta hai.
# - pd.read_csv() – CSV file load karta hai.
# - df.shape – Dataset ki rows aur columns show karta hai.
# - st.success() – Successful message show karta hai. 


# Overview Navigation

if selected_section == "Overview":


    # Step 5: Display Dataset Preview

    st.subheader("Dataset Preview")

    st.write("First 10 Rows of COVID-19 Dataset")

    st.dataframe(
        df.head(10),
        use_container_width=True
        # width="stretch"
    )


    # Code Explanation
    # - st.subheader() – Dashboard par heading show karta hai.
    # - df.head(10) – Dataset ki first 10 rows show karta hai.
    # - st.dataframe() – Interactive table display karta hai.
    # - use_container_width=Tru – Table ko available screen width deta hai.



    # Step 6: Dataset Information

    st.subheader("Dataset Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Total Rows",
            value=df.shape[0]
        )

    with col2:
        st.metric(
            label="Total Columns",
            value=df.shape[1]
        )
        
        
    # Code Explanation
    # - st.columns(2) – Dashboard par 2 columns banata hai.
    # - df.shape[0] – Total rows show karta hai.
    # - df.shape[1] – Total columns show karta hai.
    # - st.metric() – Numbers ko professional dashboard cards mein show karta hai.    



if selected_section == "Overview":
    
    # Step 7: Total Patients KPI Card

    st.subheader("Key Performance Indicators (KPIs)")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Total Patients",
            value=f"{len(df):,}"
        )
    
    
    
    # Code Explanation
    # - st.subheader() – KPI section ki heading banata hai.
    # - st.columns(3) – Dashboard par 3 columns banata hai.
    # - len(df) – Dataset ke total patient records count karta hai.
    # - st.metric() – Number ko dashboard card mein show karta hai.
    # - :, – Number ko comma format mein show karta hai.    


if selected_section == "Overview":

    # Step 8: Male Patients KPI Card

    with col2:
        male_patients = (df["SEX"] == 2).sum()

        st.metric(
            label="Male Patients",
            value=f"{male_patients:,}"
        )
    
    
    
    
        
    # Code Explanation
    # - df["SEX"] – Dataset ka gender column select karta hai.
    # - == 2 – Male patients ko identify karta hai.
    # - .sum() – Male patients ki total tadaad count karta hai.
    # - st.metric() – Dashboard par KPI card show karta hai.
    # Important: Aapke dataset mein SEX = 2 Male hai aur SEX = 1 Female hai.    

if selected_section == "Overview":

    # Step 9: Female Patients KPI Card

    with col3:
        female_patients = (df["SEX"] == 1).sum()

        st.metric(
            label="Female Patients",
            value=f"{female_patients:,}"
        )
    
    
    # Code Explanation
    # - df["SEX"] – Gender column select karta hai.
    # - == 1 – Female patients identify karta hai.
    # - .sum() – Female patients count karta hai.
    # - st.metric() – Dashboard par KPI card show karta hai.
    # Important: Aapke dataset mein:
    # - SEX = 1 Female
    # - SEX = 2 Male 




    # Step 10: Death Recorded KPI Card

    with col1:
        death_patients = (
            df["DATE_DIED"] != "9999-99-99"
        ).sum()

        st.metric(
            label="Death Recorded",
            value=f"{death_patients:,}"
        )
        
        
    # Code Explanation
    # - DATE_DIED – Death date wala column hai.
    # - "9999-99-99" – Iska matlab death record nahi hai.
    # - .sum() – Death recorded patients count karta hai.
    # - st.metric() – Dashboard par KPI card show karta hai.
    # 3. Ctrl + S press karke save karein.

    # Note: Death Recorded ka matlab dataset mein death record hona hai. No Death Recorded ko confirmed recovery nahi samajhna.    

# Overview Navigation

if selected_section == "Overview":

    # Step 11: Hospitalized Patients KPI Card

    col1, col2, col3 = st.columns(3)

    with col1:
        hospitalized_patients = (
            df["PATIENT_TYPE"] == 2
        ).sum()

        st.metric(
            label="Hospitalized Patients",
            value=f"{hospitalized_patients:,}"
        )
        
        
    # Samajh lein:
    # - PATIENT_TYPE == 2 hospital mein admit patients ko select karta hai.
    # - .sum() total hospitalized patients count karta hai.
    # - st.metric() dashboard par KPI card show karta hai.
    # - col1 first column mein Hospitalized Patients card show karta hai.



    # Step 12: Outpatients KPI Card

    with col2:
        outpatient_patients = (
            df["PATIENT_TYPE"] == 1
        ).sum()

        st.metric(
            label="Outpatients",
            value=f"{outpatient_patients:,}"
        )
        
        
    # Samajh lein:
    # - PATIENT_TYPE == 1 outpatient patients ko select karta hai.
    # - .sum() total outpatient patients count karta hai.
    # - st.metric() dashboard par KPI card show karta hai.
    # - col2 second column mein Outpatients card show karta hai.



    # Step 13: Male Hospitalized Patients KPI Card

    col4, col5, col6 = st.columns(3)

    with col4:
        male_hospitalized = (
            (df["PATIENT_TYPE"] == 2) &
            (df["SEX"] == 2)
        ).sum()

        st.metric(
            label="Male Hospitalized Patients",
            value=f"{male_hospitalized:,}"
        )

    # Code Explanation
    # - PATIENT_TYPE == 2 → Hospitalized patients select karta hai.
    # - SEX == 2 → Male patients select karta hai.
    # - & → Dono conditions ek saath check karta hai.
    # - .sum() → Total male hospitalized patients count karta hai.
    # - st.metric() → Dashboard par KPI card show karta hai.
    # Important: col4 second row ka first column hai.
    # col5 second row ka second column hai.


    # Step 14: Female Hospitalized Patients KPI Card

    with col5:
        female_hospitalized = (
            (df["PATIENT_TYPE"] == 2) &
            (df["SEX"] == 1)
        ).sum()

        st.metric(
            label="Female Hospitalized Patients",
            value=f"{female_hospitalized:,}"
        )

    # Code Explanation
    # - PATIENT_TYPE == 2 → Hospitalized patients select karta hai.
    # - SEX == 1 → Female patients select karta hai.
    # - & → Dono conditions check karta hai.
    # - .sum() → Total female hospitalized patients count karta hai.
    # - st.metric() → KPI card show karta hai.



# # Step 13: Death Recorded KPI Card

# with col6:
#     death_patients = (
#         df["DATE_DIED"] != "9999-99-99"
#     ).sum()

#     st.metric(
#         label="Death Recorded",
#         value=f"{death_patients:,}"
#     )
    
    
    
    
# Samajh lein:
# - DATE_DIED != "9999-99-99" un patients ko select karta hai jinki death date recorded hai.
# - .sum() unka total count karta hai.
# - st.metric() dashboard par KPI card show karta hai.   


# Samajh lein:
# - st.divider() dashboard mein line add karta hai.
# - st.header() Age Analysis ki heading show karta hai.
# - st.write() heading ke neeche description show karta hai.



# # Sidebar Navigation

# st.sidebar.title("COVID-19 Dashboard")

# st.sidebar.write(
#     "Explore different sections of the dashboard."
# )

# # Navigation Options

# selected_section = st.sidebar.radio(
#     "Navigate to Section",
#     [
#         "Overview",
#         "Age Analysis",
#         "Gender Analysis",
#         "Death Analysis",
#         "Health Conditions",
#         "Machine Learning",
#         "Dataset Quality"
#     ],
#     key="dashboard_navigation"
# )

# st.sidebar.divider()

# st.sidebar.info(
#     "COVID-19 Data Analytics Project"
# )

# st.sidebar.write(
#     f"Selected Section: {selected_section}"
# )


# Age Analysis Navigation

if selected_section == "Age Analysis":

    # Step 14: Age Analysis Section Heading

    st.divider()

    st.header("Age Analysis")

    st.write(
        "Explore the age distribution of COVID-19 patients "
        "through charts and statistical analysis."
    )

    # Step 15: Age Distribution Histogram

    st.subheader("Age Distribution of Patients")

    fig = px.histogram(
        df,
        x="AGE",
        nbins=30,
        title="Age Distribution of COVID-19 Patients",
        labels={
            "AGE": "Patient Age",
            "count": "Number of Patients"
        }
    )

    fig.update_layout(
        xaxis_title="Age",
        yaxis_title="Number of Patients"
    )

    st.plotly_chart(
        fig,
        # use_container_width=True
        width="stretch"
    )

    st.success(
        "Age distribution analysis completed successfully!"
    )



# # Age Analysis Navigation

# if selected_section == "Age Analysis":


#     # Step 15: Age Distribution Histogram
#     st.header("Age Analysis")
#     fig = px.histogram(
#         df,
#         x="AGE",
#         nbins=30,
#         title="Age Distribution of COVID-19 Patients",
#         labels={"AGE": "Patient Age", "count": "Number of Patients"}
#     )

#     fig.update_layout(
#         xaxis_title="Age",
#         yaxis_title="Number of Patients"
#     )

#     st.plotly_chart(
#         fig,
#         use_container_width=True
#         # width="stretch"
#     )



#     # Samajh lein:
#     # - px.histogram() age ka chart banata hai.
#     # - x="AGE" age column select karta hai.
#     # - nbins=30 chart ko 30 groups mein divide karta hai.
#     # - st.plotly_chart() dashboard par chart show karta hai.


    # Step 16: Create Age Groups

    df["AGE_GROUP"] = pd.cut(
        df["AGE"],
        # bins=[0, 18, 30, 45, 60, 120],
        bins=[-1, 18, 30, 45, 60, 120],
        labels=["0-18", "19-30", "31-45", "46-60", "60+"]
    )

    age_group_counts = df["AGE_GROUP"].value_counts().sort_index()

    st.subheader("Patients by Age Group")

    fig = px.bar(
        x=age_group_counts.index,
        y=age_group_counts.values,
        title="COVID-19 Patients by Age Group",
        labels={
            "x": "Age Group",
            "y": "Number of Patients"
        }
    )

    st.plotly_chart(
        fig, 
        use_container_width=True
    )




    # Samajh lein:
    # - pd.cut() patients ko age groups mein divide karta hai.
    # - value_counts() har group ke patients count karta hai.
    # - px.bar() bar chart banata hai.
    # - st.plotly_chart() chart dashboard par show karta hai.


# Gender Analysis Navigation

if selected_section == "Gender Analysis":
    

    # Step 17: Gender Analysis

    st.divider()

    st.header("Gender Analysis")

    # Count Male and Female Patients
    gender_counts = df["SEX"].value_counts()

    # Change Gender Numbers into Names
    gender_counts.index = gender_counts.index.map({
        1: "Female",
        2: "Male"
    })

    st.write("Number of Male and Female Patients")

    # Create Bar Chart
    fig = px.bar(
        x=gender_counts.index,
        y=gender_counts.values,
        title="COVID-19 Patients by Gender",
        labels={
            "x": "Gender",
            "y": "Number of Patients"
        }
    )

    st.plotly_chart(
        fig, 
        use_container_width=True
    )



    # Samajh lein:
    # - value_counts() Male aur Female patients count karta hai.
    # - map() numbers ko Female aur Male names mein convert karta hai.
    # - px.bar() gender ka bar chart banata hai.



    # Step 18: Gender Distribution Pie Chart

    fig = px.pie(
        names=gender_counts.index,
        values=gender_counts.values,
        title="Male vs Female Patients",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )



    # Samajh lein:
    # - px.pie() pie chart banata hai.
    # - names mein Male aur Female ke naam hain.
    # - values mein patients ki tadaad hai.
    # - hole=0.4 pie chart ko donut chart banata hai.


    # Step 19: Patient Type Analysis

    st.divider()

    st.header("Patient Type Analysis")

    # Count Hospitalized and Outpatient Patients
    patient_type_counts = df["PATIENT_TYPE"].value_counts()

    # Convert Numbers into Names
    patient_type_counts.index = patient_type_counts.index.map({
        1: "Outpatient",
        2: "Hospitalized"
    })

    st.write("Hospitalized vs Outpatient Patients")

    # Create Bar Chart
    fig = px.bar(
        x=patient_type_counts.index,
        y=patient_type_counts.values,
        title="Patients by Patient Type",
        labels={
            "x": "Patient Type",
            "y": "Number of Patients"
        }
    )

    st.plotly_chart(
        fig, 
        use_container_width=True
    )



    # Samajh lein:
    # - value_counts() dono patient types ko count karta hai.
    # - map() numbers ko names mein convert karta hai.
    # - px.bar() bar chart banata hai.
    # Ab Ctrl + S press karein.



    # Step 20: Patient Type Pie Chart

    fig = px.pie(
        names=patient_type_counts.index,
        values=patient_type_counts.values,
        title="Hospitalized vs Outpatient Patients",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )




    # Samajh lein:
    # - px.pie() pie chart banata hai.
    # - names mein Hospitalized aur Outpatient ke naam hain.
    # - values mein patients ki tadaad hai.
    # - hole=0.4 donut chart banata hai.



# Death Analysis Navigation

if selected_section == "Death Analysis":


    # Step 21: Death Analysis

    st.divider()

    st.header("Death Analysis")

    # Create Death Status
    df["DEATH_STATUS"] = df["DATE_DIED"].apply(
        lambda x: "Death Recorded" if x != "9999-99-99"
        else "No Death Recorded"
    )

    # Count Death Status
    death_counts = df["DEATH_STATUS"].value_counts()

    st.subheader("COVID-19 Death Status")

    # Create Bar Chart
    fig = px.bar(
        x=death_counts.index,
        y=death_counts.values,
        title="Death vs No Death Recorded",
        labels={
            "x": "Death Status",
            "y": "Number of Patients"
        }
    )

    st.plotly_chart(
        fig, 
        use_container_width=True
    )


    # Samajh lein:
    # - DEATH_STATUS naya column banata hai.
    # - apply() har patient ka death status check karta hai.
    # - value_counts() dono categories ko count karta hai.
    # - px.bar() death analysis ka chart banata hai.


    # Step 22: Death Status Pie Chart

    fig = px.pie(
        names=death_counts.index,
        values=death_counts.values,
        title="COVID-19 Death Status Distribution",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )



    # Samajh lein:
    # - px.pie() pie chart banata hai.
    # - names mein Death Recorded aur No Death Recorded hain.
    # - values mein patients ki tadaad hai.
    # - hole=0.4 donut chart banata hai.


    # Step 23: Death Analysis by Gender

    st.divider()

    st.subheader("Death Analysis by Gender")

    # Create Gender Names
    df["GENDER"] = df["SEX"].map({
        1: "Female",
        2: "Male"
    })

    # Count Death Status by Gender
    gender_death = df.groupby(
        ["GENDER", "DEATH_STATUS"]
    ).size().reset_index(name="Patients")

    # Create Grouped Bar Chart
    fig = px.bar(
        gender_death,
        x="GENDER",
        y="Patients",
        color="DEATH_STATUS",
        barmode="group",
        title="Death Status by Gender"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )


    # Samajh lein:
    # - GENDER numbers ko Male aur Female mein convert karta hai.
    # - groupby() gender aur death status ke mutabiq patients count karta hai.
    # - barmode="group" dono categories ke bars side-by-side dikhata hai.


# Death Analysis Navigation

if selected_section == "Death Analysis":

    # Step 24 ka complete code yahan hoga
    # Step 24: Death Analysis by Age Group

    st.divider()

    st.subheader("Death Analysis by Age Group")

    # Group Patients by Age and Death Status

    # Create AGE_GROUP if it does not exist

    if "AGE_GROUP" not in df.columns:

        df["AGE_GROUP"] = pd.cut(
            df["AGE"],
            bins=[-1, 18, 30, 45, 60, 120],
            labels=["0-18", "19-30", "31-45", "46-60", "60+"]
        )
        
        
        


    age_death = df.groupby(
        ["AGE_GROUP", "DEATH_STATUS"],
        observed=False
    ).size().reset_index(name="Patients")

    # Create Bar Chart
    fig = px.bar(
        age_death,
        x="AGE_GROUP",
        y="Patients",
        color="DEATH_STATUS",
        barmode="group",
        title="Death Status by Age Group"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )


    # Samajh lein:
    # - groupby() age group aur death status ke mutabiq patients count karta hai.
    # - observed=False tamam defined age groups ko include karta hai.
    # - barmode="group" bars ko side-by-side show karta hai.


    # Step 25: Medical Unit Analysis

    st.divider()

    st.header("Medical Unit Analysis")

    # Count Patients by Medical Unit
    medical_unit_counts = df["MEDICAL_UNIT"].value_counts().sort_index()

    st.subheader("Patients by Medical Unit")

    # Create Bar Chart
    fig = px.bar(
        x=medical_unit_counts.index,
        y=medical_unit_counts.values,
        title="COVID-19 Patients by Medical Unit",
        labels={
            "x": "Medical Unit",
            "y": "Number of Patients"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )



    # Samajh lein:
    # - value_counts() har Medical Unit ke patients count karta hai.
    # - sort_index() Medical Units ko order mein arrange karta hai.
    # - px.bar() bar chart banata hai.

    # Step 26: Death Analysis by Medical Unit

    st.subheader("Death Analysis by Medical Unit")

    # Count Death Status by Medical Unit
    medical_death = df.groupby(
        ["MEDICAL_UNIT", "DEATH_STATUS"]
    ).size().reset_index(name="Patients")

    # Create Grouped Bar Chart
    fig = px.bar(
        medical_death,
        x="MEDICAL_UNIT",
        y="Patients",
        color="DEATH_STATUS",
        barmode="group",
        title="Death Status by Medical Unit"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )

    # Samajh lein:
    # - groupby() Medical Unit aur Death Status ke mutabiq patients count karta hai.
    # - color dono death categories ko alag show karta hai.
    # - barmode="group" bars ko side-by-side dikhata hai.



# Health Conditions Navigation

if selected_section == "Health Conditions":



    # Step 27: Health Conditions Analysis

    st.divider()

    st.header("Health Conditions Analysis")

    # Select Health Condition Columns
    health_columns = [
        "DIABETES",
        "PNEUMONIA",
        "OBESITY",
        "HIPERTENSION",
        "ASTHMA"
    ]

    # Count Patients with Each Health Condition
    health_counts = {}

    for column in health_columns:
        health_counts[column] = (df[column] == 1).sum()

    # Create DataFrame
    health_df = pd.DataFrame(
        list(health_counts.items()),
        columns=["Health Condition", "Patients"]
    )

    # Create Bar Chart
    fig = px.bar(
        health_df,
        x="Health Condition",
        y="Patients",
        title="Patients by Health Condition"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )



    # Samajh lein:
    # - health_columns mein health conditions ke naam hain.
    # - for loop har condition ke patients count karta hai.
    # - pd.DataFrame() counts ko table mein convert karta hai.
    # - px.bar() health conditions ka chart banata hai.
    # Ab Ctrl + S press karein.

    # Step 28: Health Conditions Yes vs No

    st.subheader("Health Conditions: Yes vs No")

    health_comparison = []

    for column in health_columns:

        yes_count = (df[column] == 1).sum()
        no_count = (df[column] == 2).sum()

        health_comparison.append({
            "Health Condition": column,
            "Yes": yes_count,
            "No": no_count
        })

    health_comparison_df = pd.DataFrame(health_comparison)

    # Create Grouped Bar Chart
    fig = px.bar(
        health_comparison_df,
        x="Health Condition",
        y=["Yes", "No"],
        barmode="group",
        title="Health Conditions: Yes vs No"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
        # width="stretch"
    )

    # Samajh lein:
    # - yes_count condition wale patients count karta hai.
    # - no_count condition na hone wale patients count karta hai.
    # - append() results ko list mein add karta hai.
    # - barmode="group" Yes aur No bars ko side-by-side dikhata hai.


# Step 29: Age vs Death Analysis

st.divider()

st.header("Age vs Death Analysis")

# Calculate Average Age by Death Status
age_death_avg = df.groupby(
    "DEATH_STATUS"
)["AGE"].mean().reset_index()

# Create Bar Chart
fig = px.bar(
    age_death_avg,
    x="DEATH_STATUS",
    y="AGE",
    title="Average Age by Death Status",
    labels={
        "DEATH_STATUS": "Death Status",
        "AGE": "Average Age"
    },
    text_auto=".1f"
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - groupby() patients ko death status ke mutabiq divide karta hai.
# - mean() average age calculate karta hai.
# - px.bar() average age ka chart banata hai.
# - text_auto=".1f" chart par average age ek decimal place mein show karta hai.


# Step 30: COVID-19 Classification Analysis

st.divider()

st.header("COVID-19 Classification Analysis")

# Count Patients by Classification
classification_counts = (
    df["CLASIFFICATION_FINAL"]
    .value_counts()
    .sort_index()
)

st.subheader("Patients by COVID-19 Classification")

# Create Bar Chart
fig = px.bar(
    x=classification_counts.index,
    y=classification_counts.values,
    title="COVID-19 Classification Distribution",
    labels={
        "x": "Classification",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)

# Samajh lein:
# - value_counts() har classification ke patients count karta hai.
# - sort_index() classifications ko order mein arrange karta hai.
# - px.bar() classification ka chart banata hai.

# Step 31: ICU Analysis

st.divider()

st.header("ICU Analysis")

# Count ICU Status
icu_counts = df["ICU"].value_counts().sort_index()

# Create Bar Chart
fig = px.bar(
    x=icu_counts.index,
    y=icu_counts.values,
    title="Patients by ICU Status",
    labels={
        "x": "ICU Status",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - value_counts() ICU status ke patients count karta hai.
# - sort_index() values ko order mein arrange karta hai.
# - px.bar() ICU analysis ka bar chart banata hai.

# Step 32: ICU Status by Death Analysis

st.subheader("Death Status by ICU")

# Group ICU and Death Status
icu_death = df.groupby(
    ["ICU", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    icu_death,
    x="ICU",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by ICU"
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)

# Samajh lein:
# - groupby() ICU aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag colors deta hai.
# - barmode="group" bars ko side-by-side show karta hai.


# Step 33: Pneumonia Analysis

st.divider()

st.header("Pneumonia Analysis")

# Count Pneumonia Status
pneumonia_counts = df["PNEUMONIA"].value_counts().sort_index()

# Create Bar Chart
fig = px.bar(
    x=pneumonia_counts.index,
    y=pneumonia_counts.values,
    title="Patients by Pneumonia Status",
    labels={
        "x": "Pneumonia Status (1 = Yes, 2 = No)",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - value_counts() Pneumonia ke Yes aur No patients count karta hai.
# - sort_index() results ko order mein arrange karta hai.
# - px.bar() bar chart banata hai.


# Step 34: Pneumonia vs Death Analysis

st.subheader("Pneumonia vs Death Analysis")

# Group Pneumonia and Death Status
pneumonia_death = df.groupby(
    ["PNEUMONIA", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    pneumonia_death,
    x="PNEUMONIA",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Pneumonia",
    labels={
        "PNEUMONIA": "Pneumonia (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - groupby() Pneumonia aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Step 35: Diabetes Analysis

st.divider()

st.header("Diabetes Analysis")

# Count Diabetes Status
diabetes_counts = df["DIABETES"].value_counts().sort_index()

# Create Bar Chart
fig = px.bar(
    x=diabetes_counts.index,
    y=diabetes_counts.values,
    title="Patients by Diabetes Status",
    labels={
        "x": "Diabetes Status (1 = Yes, 2 = No)",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - value_counts() Diabetes ke Yes aur No patients count karta hai.
# - sort_index() results ko order mein arrange karta hai.
# - px.bar() bar chart banata hai.


# Step 36: Diabetes vs Death Analysis

st.subheader("Diabetes vs Death Analysis")

# Group Diabetes and Death Status
diabetes_death = df.groupby(
    ["DIABETES", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    diabetes_death,
    x="DIABETES",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Diabetes",
    labels={
        "DIABETES": "Diabetes (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - groupby() Diabetes aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Step 37: Hypertension Analysis

st.divider()

st.header("Hypertension Analysis")

# Count Hypertension Status
hypertension_counts = (
    df["HIPERTENSION"].value_counts().sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=hypertension_counts.index,
    y=hypertension_counts.values,
    title="Patients by Hypertension Status",
    labels={
        "x": "Hypertension (1 = Yes, 2 = No)",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)

# Samajh lein:
# - HIPERTENSION column blood pressure condition ka record rakhta hai.
# - value_counts() Yes aur No patients count karta hai.
# - px.bar() bar chart banata hai.


# Step 38: Hypertension vs Death Analysis

st.subheader("Hypertension vs Death Analysis")

# Group Hypertension and Death Status
hypertension_death = df.groupby(
    ["HIPERTENSION", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    hypertension_death,
    x="HIPERTENSION",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Hypertension",
    labels={
        "HIPERTENSION": "Hypertension (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - groupby() Hypertension aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Step 39: Obesity Analysis

st.divider()

st.header("Obesity Analysis")

# Count Obesity Status
obesity_counts = (
    df["OBESITY"].value_counts().sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=obesity_counts.index,
    y=obesity_counts.values,
    title="Patients by Obesity Status",
    labels={
        "x": "Obesity (1 = Yes, 2 = No)",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - value_counts() Obesity ke Yes aur No patients count karta hai.
# - sort_index() results ko order mein arrange karta hai.
# - px.bar() bar chart banata hai.


# Step 40: Obesity vs Death Analysis

st.subheader("Obesity vs Death Analysis")

# Group Obesity and Death Status
obesity_death = df.groupby(
    ["OBESITY", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    obesity_death,
    x="OBESITY",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Obesity",
    labels={
        "OBESITY": "Obesity (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)

# Samajh lein:
# - groupby() Obesity aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Samajh lein:
# - value_counts() Asthma ke Yes aur No patients count karta hai.
# - sort_index() results ko order mein arrange karta hai.
# - px.bar() bar chart banata hai.


# Step 42: Asthma vs Death Analysis

st.subheader("Asthma vs Death Analysis")

# Group Asthma and Death Status
asthma_death = df.groupby(
    ["ASTHMA", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    asthma_death,
    x="ASTHMA",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Asthma",
    labels={
        "ASTHMA": "Asthma (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - groupby() Asthma aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Step 43: COPD Analysis

st.divider()

st.header("COPD Analysis")

# Count COPD Status
copd_counts = (
    df["COPD"].value_counts().sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=copd_counts.index,
    y=copd_counts.values,
    title="Patients by COPD Status",
    labels={
        "x": "COPD (1 = Yes, 2 = No)",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - value_counts() COPD ke Yes aur No patients count karta hai.
# - sort_index() results ko order mein arrange karta hai.
# - px.bar() bar chart banata hai.


# Step 44: COPD vs Death Analysis

st.subheader("COPD vs Death Analysis")

# Group COPD and Death Status
copd_death = df.groupby(
    ["COPD", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    copd_death,
    x="COPD",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by COPD",
    labels={
        "COPD": "COPD (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)


# Samajh lein:
# - groupby() COPD aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Step 45: Tobacco Analysis

st.divider()

st.header("Tobacco Analysis")

# Count Tobacco Status
tobacco_counts = (
    df["TOBACCO"].value_counts().sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=tobacco_counts.index,
    y=tobacco_counts.values,
    title="Patients by Tobacco Status",
    labels={
        "x": "Tobacco (1 = Yes, 2 = No)",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)

# Samajh lein:
# - value_counts() Tobacco ke Yes aur No patients count karta hai.
# - sort_index() results ko order mein arrange karta hai.
# - px.bar() bar chart banata hai.


# Step 46: Tobacco vs Death Analysis

st.subheader("Tobacco vs Death Analysis")

# Group Tobacco and Death Status
tobacco_death = df.groupby(
    ["TOBACCO", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    tobacco_death,
    x="TOBACCO",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Tobacco",
    labels={
        "TOBACCO": "Tobacco (1 = Yes, 2 = No)",
        "Patients": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)




# Samajh lein:
# - groupby() Tobacco aur Death Status ke mutabiq patients count karta hai.
# - color death categories ko alag show karta hai.
# - barmode="group" bars ko side-by-side dikhata hai.


# Step 47: Renal Chronic Analysis

st.divider()

st.header("Renal Chronic Analysis")

# Select Valid Values (1 = Yes, 2 = No)
renal_data = df[df["RENAL_CHRONIC"].isin([1, 2])]

# Count Renal Chronic Status
renal_counts = renal_data["RENAL_CHRONIC"].value_counts().sort_index()

# Create Bar Chart
fig = px.bar(
    x=["Yes", "No"],
    y=[
        renal_counts.get(1, 0),
        renal_counts.get(2, 0)
    ],
    title="Patients by Renal Chronic Status",
    labels={
        "x": "Renal Chronic Status",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
    # width="stretch"
)



# Samajh lein:
# - isin([1, 2]) sirf valid Yes aur No values select karta hai.
# - value_counts() patients count karta hai.
# - px.bar() bar chart banata hai.



# Step 48: Renal Chronic vs Death Analysis

st.subheader("Renal Chronic vs Death Analysis")

# Select Valid Values
renal_valid = df[df["RENAL_CHRONIC"].isin([1, 2])]

# Group Renal Chronic and Death Status
renal_death = renal_valid.groupby(
    ["RENAL_CHRONIC", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Convert Numbers into Names
renal_death["RENAL_STATUS"] = renal_death["RENAL_CHRONIC"].map({
    1: "Yes",
    2: "No"
})

# Create Grouped Bar Chart
fig = px.bar(
    renal_death,
    x="RENAL_STATUS",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Renal Chronic Condition"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Samajh lein:
# - isin([1, 2]) sirf valid Yes aur No values select karta hai.
# - groupby() Renal Chronic aur Death Status ke mutabiq patients count karta hai.
# - map() numbers ko Yes aur No mein convert karta hai.
# - px.bar() grouped bar chart banata hai.


# Step 49: Cardiovascular Analysis

st.divider()

st.header("Cardiovascular Analysis")

# Select Valid Values
cardio_data = df[df["CARDIOVASCULAR"].isin([1, 2])]

# Count Cardiovascular Status
cardio_counts = (
    cardio_data["CARDIOVASCULAR"]
    .value_counts()
    .sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=["Yes", "No"],
    y=[
        cardio_counts.get(1, 0),
        cardio_counts.get(2, 0)
    ],
    title="Patients by Cardiovascular Status",
    labels={
        "x": "Cardiovascular Status",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)



# Samajh lein:
# - isin([1, 2]) sirf valid Yes aur No values select karta hai.
# - value_counts() patients count karta hai.
# - px.bar() bar chart banata hai.


# Step 50: Cardiovascular vs Death Analysis

st.subheader("Cardiovascular vs Death Analysis")

# Select Valid Values
cardio_valid = df[df["CARDIOVASCULAR"].isin([1, 2])]

# Group Cardiovascular and Death Status
cardio_death = cardio_valid.groupby(
    ["CARDIOVASCULAR", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Convert Numbers into Names
cardio_death["CARDIO_STATUS"] = cardio_death["CARDIOVASCULAR"].map({
    1: "Yes",
    2: "No"
})

# Create Grouped Bar Chart
fig = px.bar(
    cardio_death,
    x="CARDIO_STATUS",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Cardiovascular Condition"
)

st.plotly_chart(
    fig,
    use_container_width=True
)



# Samajh lein:
# - isin([1, 2]) valid Yes aur No values select karta hai.
# - groupby() Cardiovascular aur Death Status ke mutabiq patients count karta hai.
# - map() numbers ko Yes aur No mein convert karta hai.
# - px.bar() grouped bar chart banata hai.


# Step 51: Other Disease Analysis

st.divider()

st.header("Other Disease Analysis")

# Select Valid Values
other_disease_data = df[
    df["OTHER_DISEASE"].isin([1, 2])
]

# Count Other Disease Status
other_disease_counts = (
    other_disease_data["OTHER_DISEASE"]
    .value_counts()
    .sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=["Yes", "No"],
    y=[
        other_disease_counts.get(1, 0),
        other_disease_counts.get(2, 0)
    ],
    title="Patients by Other Disease Status",
    labels={
        "x": "Other Disease Status",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Samajh lein:
# - isin([1, 2]) sirf valid Yes aur No values select karta hai.
# - value_counts() patients count karta hai.
# - px.bar() bar chart banata hai.


# Step 52: Other Disease vs Death Analysis

st.subheader("Other Disease vs Death Analysis")

# Select Valid Values
other_valid = df[df["OTHER_DISEASE"].isin([1, 2])]

# Group Other Disease and Death Status
other_death = other_valid.groupby(
    ["OTHER_DISEASE", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Convert Numbers into Names
other_death["DISEASE_STATUS"] = other_death["OTHER_DISEASE"].map({
    1: "Yes",
    2: "No"
})

# Create Grouped Bar Chart
fig = px.bar(
    other_death,
    x="DISEASE_STATUS",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Other Disease"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Samajh lein:
# - isin([1, 2]) valid Yes aur No values select karta hai.
# - groupby() disease aur death status ke mutabiq patients count karta hai.
# - map() numbers ko Yes aur No mein convert karta hai.
# - px.bar() grouped bar chart banata hai.



# Step 53: ICU and Hospitalization Analysis

st.divider()

st.header("ICU and Hospitalization Analysis")

# Count Hospitalized Patients in ICU
icu_hospitalized = df[
    (df["PATIENT_TYPE"] == 2) &
    (df["ICU"] == 1)
]

# Display Total Patients
st.metric(
    label="Hospitalized Patients in ICU",
    value=f"{len(icu_hospitalized):,}"
)

# Count ICU Patients by Gender
icu_gender = icu_hospitalized["SEX"].map({
    1: "Female",
    2: "Male"
}).value_counts()

# Create Bar Chart
fig = px.bar(
    x=icu_gender.index,
    y=icu_gender.values,
    title="Hospitalized ICU Patients by Gender",
    labels={
        "x": "Gender",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Samajh lein:
# - PATIENT_TYPE == 2 hospitalized patients select karta hai.
# - ICU == 1 ICU mein admit patients select karta hai.
# - st.metric() total ICU patients show karta hai.
# - px.bar() male aur female ICU patients ka chart banata hai.


# Step 54: Interactive Gender Filter

st.divider()

st.header("Interactive Patient Filter")

# Create Gender Filter
selected_gender = st.selectbox(
    "Select Gender",
    ["All", "Male", "Female"]
)

# Apply Gender Filter
if selected_gender == "Male":
    filtered_df = df[df["SEX"] == 2]

elif selected_gender == "Female":
    filtered_df = df[df["SEX"] == 1]

else:
    filtered_df = df.copy()

# Display Filtered Patients
st.metric(
    label="Filtered Patients",
    value=f"{len(filtered_df):,}"
)

# Display Filtered Dataset
st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)



# Samajh lein:
# - st.selectbox() dropdown filter banata hai.
# - Male select karne par male patients show honge.
# - Female select karne par female patients show hongi.
# - All select karne par tamam patients show honge.
# - st.dataframe() filtered data display karta hai.


# Step 55: Patient Type Filter

st.subheader("Filter by Patient Type")

# Create Patient Type Dropdown
selected_patient_type = st.selectbox(
    "Select Patient Type",
    ["All", "Hospitalized", "Outpatient"]
)

# Apply Patient Type Filter
if selected_patient_type == "Hospitalized":
    filtered_df = filtered_df[
        filtered_df["PATIENT_TYPE"] == 2
    ]

elif selected_patient_type == "Outpatient":
    filtered_df = filtered_df[
        filtered_df["PATIENT_TYPE"] == 1
    ]

# Display Filtered Patients
st.metric(
    label="Patients After Filtering",
    value=f"{len(filtered_df):,}"
)

# Display Filtered Data
st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)


# Samajh lein:
# - st.selectbox() patient type ka dropdown banata hai.
# - Hospitalized hospital mein admit patients select karta hai.
# - Outpatient hospital mein admit na hone wale patients select karta hai.
# - filtered_df pehle wale Gender Filter ke results par bhi filter apply karta hai.


# Step 56: Death Status Filter

st.subheader("Filter by Death Status")

# Create Death Status Dropdown
selected_death_status = st.selectbox(
    "Select Death Status",
    ["All", "Death Recorded", "No Death Recorded"]
)

# Apply Death Status Filter
if selected_death_status != "All":
    filtered_df = filtered_df[
        filtered_df["DEATH_STATUS"] == selected_death_status
    ]

# Display Filtered Patients
st.metric(
    label="Final Filtered Patients",
    value=f"{len(filtered_df):,}"
)

# Display Filtered Data
st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)


# Samajh lein:
# - st.selectbox() Death Status ka dropdown banata hai.
# - Death Recorded death record wale patients select karta hai.
# - No Death Recorded baqi patients select karta hai.
# - All tamam available patients show karta hai.
# - Yeh filter Gender aur Patient Type filters ke saath kaam karega.



# Step 57: Age Range Filter

st.subheader("Filter by Age Range")

# Select Age Range
age_range = st.slider(
    "Select Patient Age",
    min_value=0,
    max_value=96,
    value=(0, 96)
)

# Apply Age Filter
filtered_df = filtered_df[
    filtered_df["AGE"].between(
        age_range[0],
        age_range[1]
    )
]

# Display Filtered Patients
st.metric(
    label="Patients Within Selected Age Range",
    value=f"{len(filtered_df):,}"
)

# Display Filtered Data
st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)



# Samajh lein:
# - st.slider() age range select karne ka slider banata hai.
# - min_value=0 minimum age set karta hai.
# - max_value=96 maximum valid age set karta hai.
# - between() selected age range ke patients filter karta hai.
# - st.metric() filtered patients ki total tadaad show karta hai.


# Step 58: Download Filtered Data

st.divider()

st.header("Download Filtered Dataset")

# Convert Filtered Data into CSV
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

# Create Download Button
st.download_button(
    label="Download CSV File",
    data=csv_data,
    file_name="covid19_filtered_data.csv",
    mime="text/csv"
)

st.success("Your filtered dataset is ready to download!")


# Samajh lein:
# - to_csv() filtered data ko CSV format mein convert karta hai.
# - index=False extra index column ko remove karta hai.
# - st.download_button() download button banata hai.
# - file_name downloaded file ka naam set karta hai.


# Step 59: Filtered Data Summary

st.divider()

st.header("Filtered Data Summary")

# Calculate Average Age
average_age = filtered_df[
    filtered_df["AGE"].between(0, 96)
]["AGE"].mean()

# Count Male Patients
male_count = (filtered_df["SEX"] == 2).sum()

# Count Female Patients
female_count = (filtered_df["SEX"] == 1).sum()

# Display Summary Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Average Age",
        value=f"{average_age:.1f}" if pd.notna(average_age) else "N/A"
    )

with col2:
    st.metric(
        label="Male Patients",
        value=f"{male_count:,}"
    )

with col3:
    st.metric(
        label="Female Patients",
        value=f"{female_count:,}"
    )
    
    
# Is code ka kaam:
# - Average Age: Filtered patients ki average age.
# - Male Patients: Male patients ki total tadaad.
# - Female Patients: Female patients ki total tadaad.
# - st.metric() dashboard par summary cards banata hai.    



# Step 60: Filtered Gender Distribution

st.divider()

st.subheader("Filtered Gender Distribution")

# Count Male and Female Patients
filtered_gender = filtered_df["SEX"].map({
    1: "Female",
    2: "Male"
}).value_counts()

# Create Pie Chart
fig = px.pie(
    names=filtered_gender.index,
    values=filtered_gender.values,
    title="Gender Distribution of Filtered Patients",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - Male aur Female patients count karega.
# - Pie Chart banayega.
# - Chart sirf filtered patients ka data show karega.


# Step 61: Filtered Patient Type Distribution

st.divider()

st.subheader("Filtered Patient Type Distribution")

# Count Patient Types
filtered_patient_type = filtered_df["PATIENT_TYPE"].map({
    1: "Outpatient",
    2: "Hospitalized"
}).value_counts()

# Create Pie Chart
fig = px.pie(
    names=filtered_patient_type.index,
    values=filtered_patient_type.values,
    title="Hospitalized vs Outpatient Patients",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - Hospitalized patients count karega.
# - Outpatient patients count karega.
# - Donut-style Pie Chart display karega.


# Step 62: Filtered Death Status Distribution

st.divider()

st.subheader("Filtered Death Status Distribution")

# Count Death Status
filtered_death_counts = filtered_df[
    "DEATH_STATUS"
].value_counts()

# Create Pie Chart
fig = px.pie(
    names=filtered_death_counts.index,
    values=filtered_death_counts.values,
    title="Death Status of Filtered Patients",
    hole=0.4
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - Death Recorded patients count karega.
# - No Death Recorded patients count karega.
# - Donut Pie Chart display karega.


# Step 63: Filtered Age Distribution

st.divider()

st.subheader("Filtered Age Distribution")

# Remove Invalid Age Values
valid_age_data = filtered_df[
    filtered_df["AGE"].between(0, 96)
]

# Create Histogram
fig = px.histogram(
    valid_age_data,
    x="AGE",
    nbins=30,
    title="Age Distribution of Filtered Patients",
    labels={
        "AGE": "Patient Age",
        "count": "Number of Patients"
    }
)

fig.update_layout(
    xaxis_title="Age",
    yaxis_title="Number of Patients"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - Filtered patients ki age select karega.
# - Invalid age values (97, 98, 99) exclude karega.
# - Histogram display karega.


# Step 64: Filtered Age Group Analysis

st.divider()

st.subheader("Filtered Patients by Age Group")

# Select Valid Age Data
valid_age_data = filtered_df[
    filtered_df["AGE"].between(0, 96)
].copy()

# Create Age Groups
valid_age_data["AGE_GROUP"] = pd.cut(
    valid_age_data["AGE"],
    bins=[0, 18, 30, 45, 60, 96],
    labels=["0-18", "19-30", "31-45", "46-60", "60+"]
)

# Count Patients in Each Age Group
filtered_age_counts = (
    valid_age_data["AGE_GROUP"]
    .value_counts()
    .sort_index()
)

# Create Bar Chart
fig = px.bar(
    x=filtered_age_counts.index.astype(str),
    y=filtered_age_counts.values,
    title="Filtered Patients by Age Group",
    labels={
        "x": "Age Group",
        "y": "Number of Patients"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)



# Is code ka kaam:
# - Patients ko 5 age groups mein divide karega.
# - Har age group ke patients count karega.
# - Bar Chart display karega.


# Step 65: Filtered Death Analysis by Gender

st.divider()

st.subheader("Filtered Death Analysis by Gender")

# Create Gender Names
filtered_gender_data = filtered_df.copy()

filtered_gender_data["GENDER"] = (
    filtered_gender_data["SEX"].map({
        1: "Female",
        2: "Male"
    })
)

# Count Gender and Death Status
filtered_gender_death = filtered_gender_data.groupby(
    ["GENDER", "DEATH_STATUS"]
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    filtered_gender_death,
    x="GENDER",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Gender (Filtered Patients)"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - Male aur Female patients ko separate karega.
# - Dono genders ka death status count karega.
# - Grouped Bar Chart display karega.



# Step 66: Filtered Death Analysis by Age Group

st.divider()

st.subheader("Filtered Death Analysis by Age Group")

# Select Valid Age Data
filtered_age_death = filtered_df[
    filtered_df["AGE"].between(0, 96)
].copy()

# Create Age Groups
filtered_age_death["AGE_GROUP"] = pd.cut(
    filtered_age_death["AGE"],
    bins=[0, 18, 30, 45, 60, 96],
    labels=["0-18", "19-30", "31-45", "46-60", "60+"]
)

# Count Death Status by Age Group
age_group_death = filtered_age_death.groupby(
    ["AGE_GROUP", "DEATH_STATUS"],
    observed=False
).size().reset_index(name="Patients")

# Create Grouped Bar Chart
fig = px.bar(
    age_group_death,
    x="AGE_GROUP",
    y="Patients",
    color="DEATH_STATUS",
    barmode="group",
    title="Death Status by Age Group (Filtered Patients)"
)

st.plotly_chart(
    fig,
    use_container_width=True
)



# Is code ka kaam:
# - Patients ko age groups mein divide karega.
# - Har age group ka death status count karega.
# - Death aur No Death Recorded ka comparison dikhayega.



# Step 67: Filtered Health Conditions Analysis

st.divider()

st.subheader("Filtered Health Conditions Analysis")

# Health Condition Columns
health_columns = [
    "DIABETES",
    "PNEUMONIA",
    "OBESITY",
    "HIPERTENSION",
    "ASTHMA"
]

# Count Patients with Each Condition
filtered_health_counts = []

for column in health_columns:

    yes_count = (filtered_df[column] == 1).sum()

    filtered_health_counts.append({
        "Health Condition": column,
        "Patients": yes_count
    })

# Create DataFrame
filtered_health_df = pd.DataFrame(
    filtered_health_counts
)

# Create Bar Chart
fig = px.bar(
    filtered_health_df,
    x="Health Condition",
    y="Patients",
    title="Health Conditions in Filtered Patients"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - Diabetes, Pneumonia, Obesity, Hypertension aur Asthma count karega.
# - Sirf selected patients ka data use karega.
# - Bar Chart display karega.


# Step 68: Filtered Health Conditions vs Death

st.divider()

st.subheader("Health Conditions vs Death Analysis")

# Health Condition Columns
health_columns = [
    "DIABETES",
    "PNEUMONIA",
    "OBESITY",
    "HIPERTENSION",
    "ASTHMA"
]

health_death_data = []

for column in health_columns:

    valid_data = filtered_df[
        filtered_df[column].isin([1, 2])
    ]

    for status, label in [(1, "Yes"), (2, "No")]:

        count = (
            (valid_data[column] == status)
            & (valid_data["DEATH_STATUS"] == "Death Recorded")
        ).sum()

        health_death_data.append({
            "Health Condition": column,
            "Condition Status": label,
            "Death Recorded": count
        })

# Create DataFrame
health_death_df = pd.DataFrame(health_death_data)

# Create Bar Chart
fig = px.bar(
    health_death_df,
    x="Health Condition",
    y="Death Recorded",
    color="Condition Status",
    barmode="group",
    title="Death Recorded by Health Condition"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# Is code ka kaam:
# - 5 health conditions ka analysis karega.
# - Yes aur No categories compare karega.
# - Sirf filtered patients ka Death Recorded count show karega.


# Step 69: Machine Learning Model Performance

st.divider()

st.header("Machine Learning Model Performance")

# Model Performance Values
accuracy = 0.753223
precision = 0.625279
recall = 0.623803
f1_score = 0.624540

# Create Four Columns
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Accuracy",
        value=f"{accuracy * 100:.2f}%"
    )

with col2:
    st.metric(
        label="Precision",
        value=f"{precision * 100:.2f}%"
    )

with col3:
    st.metric(
        label="Recall",
        value=f"{recall * 100:.2f}%"
    )

with col4:
    st.metric(
        label="F1 Score",
        value=f"{f1_score * 100:.2f}%"
    )

st.info(
    "These metrics show the performance of our "
    "Logistic Regression model on the test dataset."
)


# Is code ka kaam:
# - Accuracy: 75.32%
# - Precision: 62.53%
# - Recall: 62.38%
# - F1 Score: 62.45%
# Yeh aapke pehle se trained Logistic Regression model ke results hain.


# Step 70: Classification Report

st.divider()

st.subheader("Machine Learning Classification Report")

# Get Project Folder
project_folder = Path(__file__).resolve().parent.parent

# Classification Report File Path
report_path = (
    project_folder
    / "Machine_Learning_Results"
    / "classification_report.csv"
)

# Load and Display Report
if report_path.exists():

    report_df = pd.read_csv(report_path)

    st.dataframe(
        report_df,
        use_container_width=True
    )

else:
    st.warning("Classification Report file not found.")
    



# Is code ka kaam:
# - classification_report.csv file load karega.
# - Precision, Recall, F1-score aur Support display karega.
# - Agar file nahi mili to warning show karega.

# Step 71: Confusion Matrix Display

st.divider()

st.subheader("Machine Learning Confusion Matrix")

# Get Project Folder
project_folder = Path(__file__).resolve().parent.parent

# Confusion Matrix Image Path
confusion_matrix_path = (
    project_folder
    / "reports"
    / "final_confusion_matrix.png"
)

# Display Confusion Matrix
if confusion_matrix_path.exists():

    st.image(
        str(confusion_matrix_path),
        caption="COVID-19 Model Confusion Matrix",
        use_container_width=True
    )

else:
    st.warning("Confusion Matrix image not found.")


# Is code ka kaam:
# - Confusion Matrix image load karega.
# - Dashboard par image display karega.
# - File missing hone par warning show karega.


# Step 73: Feature Importance Analysis

st.divider()

st.header("Machine Learning Feature Analysis")

# Feature Coefficients
feature_data = pd.DataFrame({
    "Feature": [
        "PATIENT_TYPE",
        "AGE",
        "PNEUMONIA",
        "SEX",
        "OBESITY",
        "HIPERTENSION",
        "DIABETES"
    ],

    "Coefficient": [
        1.017836,
        0.595091,
        -0.447653,
        0.227751,
        0.073420,
        0.057453,
        -0.019892
    ]
})

# Create Bar Chart
fig = px.bar(
    feature_data,
    x="Feature",
    y="Coefficient",
    title="Logistic Regression Feature Coefficients",
    color="Coefficient"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.info(
    "Positive and negative coefficients show the direction "
    "of association with the model prediction. "
    "They do not prove cause and effect."
)


# Is code ka kaam:
# - Machine Learning features ke coefficients show karega.
# - Positive aur negative values compare karega.
# - Bar Chart display karega.



# Step 74: COVID-19 Model Predictions

st.divider()

st.header("Machine Learning Predictions")

# Get Project Folder
project_folder = Path(__file__).resolve().parent.parent

# Predictions File Path
predictions_path = (
    project_folder
    / "Machine_Learning_Results"
    / "covid_predictions.csv"
)

# Load Predictions
if predictions_path.exists():

    predictions_df = pd.read_csv(predictions_path)

    st.success("Predictions Loaded Successfully!")

    st.subheader("Predictions Dataset Preview")

    st.dataframe(
        predictions_df.head(20),
        use_container_width=True
    )

    st.metric(
        label="Total Predictions",
        value=f"{len(predictions_df):,}"
    )

else:
    st.warning("Predictions file not found.")
    
    
# Is code ka kaam:
# - covid_predictions.csv file load karega.
# - Pehli 20 predictions show karega.
# - Total predictions ki tadaad display karega.

# Purana Step 77: Prediction Results Distribution wala code remove karke uski jagah yeh code paste karein:

# Step 75: Prediction Results Distribution

st.divider()

st.subheader("Prediction Results Distribution")

if "Predicted Result" in predictions_df.columns:

    # Count Predictions
    prediction_counts = (
        predictions_df["Predicted Result"]
        .value_counts()
        .sort_index()
    )

    # Convert Prediction Labels
    prediction_labels = prediction_counts.index.map(
        lambda x: {
            0: "No Death Predicted",
            1: "Death Predicted"
        }.get(x, str(x))
    )

    # Create Bar Chart
    fig = px.bar(
        x=prediction_labels,
        y=prediction_counts.values,
        title="Predicted Death vs No Death",
        labels={
            "x": "Prediction Result",
            "y": "Number of Patients"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.warning("Predicted Result column not found.")


# Step 75: Prediction Results Distribution

# st.divider()

# st.subheader("Prediction Results Distribution")

# # Check Prediction Column
# prediction_column = "PREDICTED_DEATH"

# if prediction_column in predictions_df.columns:

#     # Count Predictions
#     prediction_counts = (
#         predictions_df[prediction_column]
#         .value_counts()
#         .sort_index()
#     )

#     # Convert Numbers into Labels
#     prediction_counts.index = prediction_counts.index.map({
#         0: "No Death Predicted",
#         1: "Death Predicted"
#     })

#     # Create Bar Chart
#     fig = px.bar(
#         x=prediction_counts.index,
#         y=prediction_counts.values,
#         title="Predicted Death vs No Death",
#         labels={
#             "x": "Prediction Result",
#             "y": "Number of Patients"
#         }
#     )

#     st.plotly_chart(
#         fig,
#        # use_container_width=True
#     )

# else:
#     st.warning(
#         "PREDICTED_DEATH column not found. "
#         "Please check your CSV column names."
#     )
    
# Is code ka kaam:
# - Predictions mein Death aur No Death count karega.
# - Bar Chart banayega.
# - Agar prediction column ka naam different hua to warning show karega.

# Step 96: Fix Prediction Results Pie Chart
# Ab purana Step 78: Prediction Results Pie Chart wala code remove karke yeh paste karein:

# Step 76: Prediction Results Pie Chart

st.divider()

st.subheader("Prediction Results Percentage")

if "Predicted Result" in predictions_df.columns:

    # Count Predictions
    prediction_counts = (
        predictions_df["Predicted Result"]
        .value_counts()
    )

    # Convert Prediction Labels
    prediction_labels = prediction_counts.index.map(
        lambda x: {
            0: "No Death Predicted",
            1: "Death Predicted"
        }.get(x, str(x))
    )

    # Create Pie Chart
    fig = px.pie(
        names=prediction_labels,
        values=prediction_counts.values,
        title="Death Prediction Distribution",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.warning("Prediction data not found.")



# Step 76: Prediction Results Pie Chart

# st.divider()

# st.subheader("Prediction Results Percentage")

# # Check Prediction Column
# if (
#     "predictions_df" in globals()
#     and "PREDICTED_DEATH" in predictions_df.columns
# ):

#     # Count Predictions
#     prediction_counts = (
#         predictions_df["PREDICTED_DEATH"]
#         .value_counts()
#         .sort_index()
#     )

#     # Convert Numbers into Labels
#     prediction_labels = prediction_counts.index.map({
#         0: "No Death Predicted",
#         1: "Death Predicted"
#     })

#     # Create Pie Chart
#     fig = px.pie(
#         names=prediction_labels,
#         values=prediction_counts.values,
#         title="Death Prediction Distribution",
#         hole=0.4
#     )

#     st.plotly_chart(
#         fig,
#        use_container_width=True
#     )

# else:
#     st.warning("Prediction data or column not found.")
    


# Is code ka kaam:
# - Death aur No Death predictions count karega.
# - Donut-style Pie Chart banayega.
# - Dono categories ka percentage show karega.


# Step 77: Machine Learning Model Information

st.divider()

st.header("About Our Machine Learning Model")

st.write(
    "Our project uses Logistic Regression "
    "to analyze COVID-19 patient data."
)

# Model Information
col1, col2 = st.columns(2)

with col1:
    st.info("**Model Name:** Logistic Regression")

with col2:
    st.info("**Training Method:** 80% Training, 20% Testing")

st.subheader("Features Used in Prediction")

features = [
    "Age",
    "Gender",
    "Patient Type",
    "Pneumonia",
    "Diabetes",
    "Hypertension",
    "Obesity"
]

for feature in features:
    st.write("•", feature)

st.warning(
    "This model is an educational project. "
    "Its predictions are not medical diagnoses "
    "or a substitute for professional medical advice."
)


# Is code ka kaam:
# - Model ka naam show karega.
# - Training aur testing ratio display karega.
# - Prediction mein use hone wale features show karega.
# - Educational-use disclaimer display karega.


# # Step 78: Dashboard Footer

# st.divider()

# st.markdown(
#     """
#     <div style="text-align: center; padding: 20px;">

#         <h3 style="color: #1F4E79;">
#             COVID-19 Data Analytics Dashboard
#         </h3>

#         <p>
#             Exploratory Data Analysis & Machine Learning
#         </p>

#         <p>
#             Developed using Python, Pandas, Plotly and Streamlit
#         </p>

#         <p style="font-size: 13px; color: gray;">
#             Educational Project | 2026
#         </p>

#     </div>
#     """,
#     unsafe_allow_html=True
# )


# st.divider()

# st.markdown(
#     "<h1 style='color: blue;'>TEST DASHBOARD</h1>",
#     unsafe_allow_html=True
# )



# st.divider()

# st.markdown(
#     """
#     <div style="text-align: center; padding: 20px;">

#         <h3 style="color: #1F4E79;">
#             COVID-19 Data Analytics Dashboard
#         </h3>

#         <p>
#             Exploratory Data Analysis & Machine Learning
#         </p>

#         <p>
#             Developed using Python, Pandas, Plotly and Streamlit
#         </p>

#         <p style="font-size: 13px; color: gray;">
#             Educational Project | 2026
#         </p>

#     </div>
#     """,
#     unsafe_allow_html=True
# )








st.divider()

st.markdown(
    "<h3 style='color: #1F4E79; text-align: center;'>COVID-19 Data Analytics Dashboard</h3>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center;'>Exploratory Data Analysis & Machine Learning</p>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center;'>Developed using Python, Pandas, Plotly and Streamlit</p>",
    unsafe_allow_html=True
)

st.caption("Educational Project | 2026")








# Is code ka kaam:
# - Dashboard ka title show karega.
# - Project technologies display karega.
# - Footer ko professional look dega.



# Step 79: Professional Dashboard Styling

st.markdown(
    """
    <style>

    /* Main Dashboard Background */
    .stApp {
        background-color: #F5F8FC;
    }

    /* Main Headings */
    h1, h2, h3 {
        color: #1F4E79;
    }

    /* Metric Cards */
    [data-testid="stMetric"] {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #D9E2F3;
        box-shadow: 2px 2px 5px #D9D9D9;
    }

    /* DataFrames */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)



# Step 79: Professional Dashboard Styling

st.markdown(
    """
    <style>

    /* Main Dashboard Background */
    .stApp {
        background-color: #F5F8FC;
    }

    /* Main Headings */
    h1, h2, h3 {
        color: #1F4E79;
    }

    /* Metric Cards */
    [data-testid="stMetric"] {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #D9E2F3;
        box-shadow: 2px 2px 5px #D9D9D9;
    }

    /* DataFrames */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)



# Is code ka kaam:
# - Dashboard ka background change karega.
# - Headings ko professional color dega.
# - KPI cards ko stylish banayega.
# - Tables ke corners rounded karega.


# Step 80: Dataset Quality Analysis

st.divider()

st.header("Dataset Quality Analysis")

# Calculate Dataset Quality
total_missing = df.isnull().sum().sum()

total_duplicates = df.duplicated().sum()

total_records = len(df)

# Display Quality Metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Missing Values",
        value=f"{total_missing:,}"
    )

with col2:
    st.metric(
        label="Duplicate Records",
        value=f"{total_duplicates:,}"
    )

with col3:
    st.metric(
        label="Total Records",
        value=f"{total_records:,}"
    )

# Display Missing Values by Column
st.subheader("Missing Values by Column")

missing_data = df.isnull().sum()

missing_df = pd.DataFrame({
    "Column": missing_data.index,
    "Missing Values": missing_data.values
})

st.dataframe(
    missing_df,
    use_container_width=True
)


# Is code ka kaam:
# - Total missing values count karega.
# - Duplicate records count karega.
# - Total dataset records show karega.
# - Har column ke missing values display karega.

# step 92

# Step 92: Missing Values Visualization

missing_data = df.isnull().sum()

missing_data = missing_data[missing_data > 0]

if not missing_data.empty:

    fig = px.bar(
        x=missing_data.index,
        y=missing_data.values,
        title="Missing Values by Column",
        labels={
            "x": "Column Name",
            "y": "Missing Values"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.success("No missing values found!")


# Step 81: Dataset Statistical Summary

st.divider()

st.header("Dataset Statistical Summary")

# Calculate Statistical Summary
summary_df = df.describe().round(2)

# Display Summary
st.subheader("Numerical Columns Statistics")

st.dataframe(
    summary_df,
    use_container_width=True
)

# Display Column Information
st.subheader("Dataset Column Information")

column_info = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Non-Null Values": df.notnull().sum().values
})

st.dataframe(
    column_info,
    use_container_width=True
)


# Is code ka kaam:
# - Mean: Average value.
# - Std: Data ka spread.
# - Min: Sab se chhoti value.
# - Max: Sab se bari value.
# - Column Information: Har column ka data type aur available records.



# Step 82: Download Complete Dataset

st.divider()

st.header("Download Complete Dataset")

# Convert Complete Dataset into CSV
complete_csv = df.to_csv(
    index=False
).encode("utf-8")

# Create Download Button
st.download_button(
    label="Download Complete COVID-19 Dataset",
    data=complete_csv,
    file_name="covid19_complete_cleaned_dataset.csv",
    mime="text/csv"
)

st.success(
    "Complete COVID-19 dataset is ready to download!"
)


# Is code ka kaam:
# - Complete cleaned dataset ko CSV mein convert karega.
# - Download button create karega.
# - Dataset computer mein save karne dega.

# Step 83: Dashboard Sidebar Navigation

# st.sidebar.title("COVID-19 Dashboard")

# st.sidebar.write(
#     "Explore different sections of the dashboard."
# )

# Navigation Options
# selected_section = st.sidebar.radio(
#     "Navigate to Section",
#     [
#         "Overview",
#         "Age Analysis",
#         "Gender Analysis",
#         "Death Analysis",
#         "Health Conditions",
#         "Machine Learning",
#         "Dataset Quality"
#     ],
#     # key="dashboard_navigation"
#     key="dashboard_navigation_2"
# )

# st.sidebar.divider()

# st.sidebar.info(
#     "COVID-19 Data Analytics Project"
# )

# st.sidebar.write(
#     f"Selected Section: {selected_section}"
# )
# Step 87: Overview Navigation

if selected_section == "Overview":

    st.subheader("Overview Section")

    st.info(
        "Welcome to COVID-19 Data Analytics Dashboard."
    )

    st.write(
        "Explore COVID-19 patient records, "
        "data analysis and machine learning."
    )









# Step 83: Dashboard Sidebar Navigation

# st.sidebar.title("COVID-19 Dashboard")

# st.sidebar.write(
#     "Explore different sections of the dashboard."
# )

# selected_section = st.sidebar.radio(
#     "Navigate to Section",
#     [
#         "Overview",
#         "Age Analysis",
#         "Gender Analysis",
#         "Death Analysis",
#         "Health Conditions",
#         "Machine Learning",
#         "Dataset Quality"
#     ]
# )



# # Step 84a: Sidebar Navigation Key

# selected_section = st.sidebar.radio(
#     "Navigate to Section",
#     [
#         "Overview",
#         "Age Analysis",
#         "Gender Analysis",
#         "Death Analysis",
#         "Health Conditions",
#         "Machine Learning",
#         "Dataset Quality"
#     ],
#     key="dashboard_navigation"
# )

# selected_section = st.sidebar.radio(
#     "Navigate to Section",
#     [
#         "Overview",
#         "Age Analysis",
#         "Gender Analysis",
#         "Death Analysis",
#         "Health Conditions",
#         "Machine Learning",
#         "Dataset Quality"
#     ],
#     key="dashboard_navigation"
# )

# st.sidebar.divider()

# st.sidebar.info(
#     "COVID-19 Data Analytics Project"
# )

# st.sidebar.write(
#     f"Selected Section: {selected_section}"
# )




# st.sidebar.divider()

# st.sidebar.info(
#     "COVID-19 Data Analytics Project"
# )

# st.sidebar.write(
#     f"Selected Section: {selected_section}"
# )




# Is code ka kaam:
# - Left sidebar mein navigation menu banayega.
# - User different sections select kar sakega.
# - Selected section ka naam show karega.
# Important: Filhaal yeh menu section select karta hai, page ko automatically us section tak scroll nahi karta.







# Step 84: Patient Record Search

st.divider()

st.header("Search Patient Records")

# Enter Patient Age
search_age = st.number_input(
    "Enter Patient Age",
    min_value=0,
    max_value=96,
    value=30
)

# Search Button
if st.button("Search Patients"):

    search_results = df[
        df["AGE"] == search_age
    ]

    st.subheader("Search Results")

    st.metric(
        label="Matching Patients",
        value=f"{len(search_results):,}"
    )

    st.dataframe(
        search_results.head(50),
        use_container_width=True
    )

    if len(search_results) == 0:
        st.warning("No matching patient records found.")
        
        
        
        
# Is code ka kaam:
# - Patient ki age enter karne dega.
# - Matching records search karega.
# - Maximum 50 records display karega.
# - Matching patients ki total tadaad show karega.


# Step 85: Download Patient Search Results

st.divider()

st.header("Download Search Results")

# Check Whether Search Results Exist
if "search_results" in globals():

    # Convert Search Results into CSV
    search_csv = search_results.to_csv(
        index=False
    ).encode("utf-8")

    # Download Button
    st.download_button(
        label="Download Search Results",
        data=search_csv,
        file_name="covid_patient_search_results.csv",
        mime="text/csv"
    )

else:
    st.info("Please search for patient records first.")
    
    
# Is code ka kaam:
# - Search results ko CSV format mein convert karega.
# - Download button display karega.
# - Patient search results computer mein save karne dega.


# Step 86: About COVID-19 Dataset

st.divider()

st.header("About COVID-19 Dataset")

st.write(
    """
    This dataset contains information about COVID-19 patients.

    It is used for Exploratory Data Analysis (EDA)
    and Machine Learning.
    """
)

# Dataset Details
col1, col2 = st.columns(2)

with col1:
    st.info("**Dataset Type:** COVID-19 Patient Records")

    st.info("**Analysis:** Exploratory Data Analysis")

with col2:
    st.info("**Machine Learning:** Logistic Regression")

    st.info("**Visualization:** Plotly Charts")

st.subheader("Important Dataset Columns")

important_columns = [
    "AGE",
    "SEX",
    "PATIENT_TYPE",
    "DATE_DIED",
    "PNEUMONIA",
    "DIABETES",
    "OBESITY",
    "ICU"
]

st.write(important_columns)



# Is code ka kaam:
# - Dataset ka introduction show karega.
# - EDA aur Machine Learning details display karega.
# - Important dataset columns ki list show karega.


# Step 87: Project Conclusion

st.divider()

st.header("Project Conclusion")

st.write(
    """
    This project analyzes COVID-19 patient data
    using Python and Data Science techniques.

    Exploratory Data Analysis helps us understand
    patient information, health conditions and
    death records.

    Machine Learning uses Logistic Regression
    to predict death-related outcomes.

    Interactive visualizations make the analysis
    easier to understand.
    """
)

st.success(
    "COVID-19 Data Analytics Project Completed Successfully!"
)



# Is code ka kaam:
# - Project ka conclusion show karega.
# - EDA aur Machine Learning ka purpose explain karega.
# - Dashboard par completion message display karega.



# # Step 88: Final Project Information

# st.divider()

# st.header("Project Information")

# # Project Details
# project_details = {
#     "Project Name": "COVID-19 Data Analytics Dashboard",
#     "Programming Language": "Python",
#     "Dashboard Framework": "Streamlit",
#     "Data Analysis": "Pandas and NumPy",
#     "Data Visualization": "Plotly and Matplotlib",
#     "Machine Learning": "Logistic Regression"
# }

# # Convert Dictionary into DataFrame
# project_df = pd.DataFrame(
#     list(project_details.items()),
#     columns=["Category", "Details"]
# )

# # Display Project Information
# st.dataframe(
#     project_df,
#     use_container_width=True
# ,
#     hide_index=True
# )

# st.success("Project Information Displayed Successfully!")

# Step 88: Final Project Information

st.divider()

st.header("Project Information")

# Project Details
project_details = {
    "Project Name": "COVID-19 Data Analytics Dashboard",
    "Programming Language": "Python",
    "Dashboard Framework": "Streamlit",
    "Data Analysis": "Pandas and NumPy",
    "Data Visualization": "Plotly and Matplotlib",
    "Machine Learning": "Logistic Regression"
}

# Convert Dictionary into DataFrame
project_df = pd.DataFrame(
    list(project_details.items()),
    columns=["Category", "Details"]
)

# Display Project Information
st.dataframe(
    project_df,
    use_container_width=True,
    hide_index=True
)

st.success("Project Information Displayed Successfully!")






# Is code ka kaam:
# - Project ka naam show karega.
# - Programming language display karega.
# - Libraries aur frameworks ki information dega.
# - Project information ki professional table banayega.



#  Run COVID-19 Dashboard
# Ab hum apna dashboard browser mein run karenge aur check karenge ke sab kuch properly work kar raha hai ya nahi.
# Step 1: Open VS Code Terminal
# VS Code mein:
# 1. Apna COVID_EDA_Project folder open rakhein.
# 2. Top menu se Terminal par click karein.
# 3. New Terminal select karein.
# Step 2: Run Dashboard
# Terminal mein yeh command paste karein:
# streamlit run COVID_Dashboard/dashboard.py

# Press Enter.
# Step 3: Browser Check
# Browser automatically open hona chahiye. Aapka dashboard is address par chalega:

# http://localhost:8501
# Step 4: Check Dashboard
# Check karein:
# - Dashboard heading show ho rahi hai?
# - KPI cards display ho rahe hain?
# - Charts properly show ho rahe hain?
# - Machine Learning results load ho rahe hain?
# - Download buttons work kar rahe hain?
# Important: Agar terminal mein koi red error aaye, uska screenshot bhej dein. Hum pehle error fix karenge, phir dashboard ko professional final look denge.

# streamlit run COVID_Dashboard/dashboard.py
# run stup
# cd "C:\Users\Admin\Downloads\SMIT-096-Ai-B5-2026(Zarq)B 3 4 to 5\data set testing\COVID_EDA_Project"
# Step 89: Check Prediction CSV Columns

# st.divider()

# st.header("Prediction CSV Column Names")

# if "predictions_df" in globals():

#     st.write(
#         "Available Columns:"
#     )

#     st.write(
#         predictions_df.columns.tolist()
#     )

# else:
#     st.warning("Prediction dataset is not loaded.")
    
    

# # Step 90: Display Prediction Column Names

# st.divider()

# st.header("DEBUG: Prediction Dataset")

# st.write("Prediction Dataset Columns:")

# st.write(predictions_df.columns.tolist())

# st.write("First 5 Rows:")

# st.dataframe(predictions_df.head())





# # Step 91: Dashboard Footer

# st.markdown("""
# <hr>

# <div style="text-align: center;">

#     <h3 style="color: #1F4E79;">
#         COVID-19 Data Analytics Dashboard
#     </h3>

#     <p>
#         Exploratory Data Analysis & Machine Learning
#     </p>

#     <p>
#         Developed using Python, Pandas, Plotly and Streamlit
#     </p>

#     <p style="font-size: 13px; color: gray;">
#         Educational Project | 2026
#     </p>

# </div>
# """, unsafe_allow_html=True)


# st.markdown("""
# <h3 style="color: #1F4E79; text-align: center;">
#     COVID-19 Data Analytics Dashboard
# </h3>

# <p style="text-align: center;">
#     Exploratory Data Analysis & Machine Learning
# </p>

# <p style="text-align: center;">
#     Developed using Python, Pandas, Plotly and Streamlit
# </p>

# <p style="font-size: 13px; color: gray; text-align: center;">
#     Educational Project | 2026
# </p>
# """, unsafe_allow_html=True)

# Step 93: About Our Machine Learning Model

st.divider()

st.header("About Our Machine Learning Model")

st.write(
    "Our project uses Logistic Regression "
    "to analyze COVID-19 patient data."
)

st.write("**Model Name:** Logistic Regression")
st.write("**Training Method:** 80% Training, 20% Testing")

st.subheader("Features Used in Prediction")

features = [
    "Age",
    "Gender",
    "Patient Type",
    "Pneumonia",
    "Diabetes",
    "Hypertension",
    "Obesity"
]

for feature in features:
    st.write(f"- {feature}")

st.info(
    "This model is an educational project. "
    "Its predictions are not medical diagnoses "
    "or a substitute for professional medical advice."
)




# Step 94: Final Project Summary

st.divider()

st.header("Final Project Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Patients",
        # f"{len(df_clean):,}"
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "Model Accuracy",
        "75.32%"
    )

with col3:
    st.metric(
        "Total Features",
        "7"
    )

st.success(
    "COVID-19 Data Analytics and Machine Learning "
    "Dashboard completed successfully!"
)

















st.markdown("""
<h3 style="color: #1F4E79; text-align: center;">
    COVID-19 Data Analytics Dashboard
</h3>

<p style="text-align: center;">
    Exploratory Data Analysis & Machine Learning
</p>

<p style="text-align: center;">
    Developed using Python, Pandas, Plotly and Streamlit
</p>

<p style="font-size: 13px; color: gray; text-align: center;">
    Educational Project | TARIQ KK | 2026
</p>
""", unsafe_allow_html=True)



# Step 95: Download Project Summary

st.divider()

st.header("Download Project Summary")

summary_data = pd.DataFrame({
    "Project Detail": [
        "Total Patients",
        "Model Name",
        "Model Accuracy",
        "Training Data",
        "Testing Data"
    ],
    "Value": [
        len(df),
        "Logistic Regression",
        "75.32%",
        "80%",
        "20%"
    ]
})

# st.dataframe(summary_data, use_container_width=Tru)

csv_data = summary_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Project Summary CSV",
    data=csv_data,
    file_name="COVID_Project_Summary.csv",
    mime="text/csv"
)



# Step 96: Download Machine Learning Predictions

st.divider()

st.header("Download Prediction Results")

st.write(
    "Download the Machine Learning prediction results "
    "as a CSV file."
)

prediction_csv = predictions_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Prediction Results CSV",
    data=prediction_csv,
    file_name="COVID_Prediction_Results.csv",
    mime="text/csv"
)




# Step 97: Project Methodology

st.divider()

st.header("Project Methodology")

st.subheader("1. Data Collection")
st.write("COVID-19 patient dataset was used for this project.")

st.subheader("2. Data Cleaning")
st.write(
    "Duplicate records were removed and missing values "
    "were handled during data preprocessing."
)

st.subheader("3. Exploratory Data Analysis")
st.write(
    "Patient age, gender, health conditions and death records "
    "were analyzed using charts and tables."
)

st.subheader("4. Machine Learning")
st.write(
    "Logistic Regression was used to predict the death outcome."
)

st.subheader("5. Model Evaluation")
st.write(
    "The model was evaluated using accuracy, precision, "
    "recall and F1-score."
)

st.success("Project methodology displayed successfully!")




# Step 98: Dashboard Navigation Guide

st.divider()

st.header("Dashboard Navigation Guide")

navigation_sections = [
    "Dataset Overview",
    "Patient Demographics",
    "Health Conditions Analysis",
    "Death Analysis",
    "Machine Learning Results",
    "Prediction Results",
    "Project Summary"
]

for section in navigation_sections:
    st.write(f"- {section}")

st.info(
    "Explore each section to understand the COVID-19 "
    "dataset and Machine Learning results."
)





# Step 99: Dashboard Final Statistics

st.divider()

st.header("Dashboard Final Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Patients",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "Model Accuracy",
        "75.32%"
    )

with col3:
    st.metric(
        "ML Algorithm",
        "Logistic Regression"
    )

st.success(
    "All project statistics are displayed successfully!"
)




# Step 100: Final Dashboard Completion Message

st.divider()

st.header("Project Completed Successfully!")

st.markdown(
    """
    ### COVID-19 Data Analytics & Machine Learning Dashboard

    This project includes:

    - Data Analysis (EDA)
    - Data Visualization
    - Patient Health Analysis
    - Machine Learning
    - Model Evaluation
    - Death Prediction Results
    - CSV Downloads
    """
)

st.success(
    "Congratulations! Your COVID-19 Dashboard is ready."
)

st.balloons()



# Step 101: Dashboard Error Testing
# 1. VS Code mein Terminal open karein.
# 2. Check karein ke Streamlit dashboard running hai.
# 3. Browser mein dashboard refresh karein.
# 4. Dashboard ke top se bottom tak check karein:
#    - Dataset Overview
#    - Charts and Graphs
#    - Filters
#    - Machine Learning Results
#    - Prediction Results
#    - Download Buttons
#    - Final Completion Message





# Step 101: Dashboard Dataset Validation

st.divider()

st.header("Dataset Validation")

st.write("Dataset Loaded:", not df.empty)

st.write("Total Rows:", f"{len(df):,}")

st.write("Total Columns:", len(df.columns))

st.write("Column Names:")

st.write(df.columns.tolist())

if not df.empty:
    st.success("Dataset validation successful!")
else:
    st.error("Dataset is empty. Please check the CSV file.")
    
    
    
    
   # Step 102: Check Duplicate Records

st.divider()

st.header("Duplicate Records Analysis")

duplicate_count = df.duplicated().sum()

unique_count = len(df) - duplicate_count

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Duplicate Records",
        f"{duplicate_count:,}"
    )

with col2:
    st.metric(
        "Unique Records",
        f"{unique_count:,}"
    )

if duplicate_count == 0:
    st.success("No duplicate records found!")
else:
    st.warning(
        f"{duplicate_count:,} duplicate records found."
    )
    
    

    
# Step 102: Check Duplicate Records

st.divider()

st.header("Duplicate Records Analysis")

duplicate_count = df.duplicated().sum()

unique_count = len(df) - duplicate_count

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Duplicate Records",
        f"{duplicate_count:,}"
    )

with col2:
    st.metric(
        "Unique Records",
        f"{unique_count:,}"
    )

if duplicate_count == 0:
    st.success("No duplicate records found!")
else:
    st.warning(
        f"{duplicate_count:,} duplicate records found."
    )    
    
    
    
# Step 103: Missing Values Analysis

st.divider()

st.header("Missing Values Analysis")

missing_values = df.isnull().sum()

missing_df = pd.DataFrame({
    "Column Name": missing_values.index,
    "Missing Values": missing_values.values
})

missing_df = missing_df[
    missing_df["Missing Values"] > 0
]

if missing_df.empty:
    st.success("No missing values found in the dataset!")
else:
    st.dataframe(
        missing_df,
        use_container_width=True
    )

    st.metric(
        "Total Missing Values",
        f"{missing_df['Missing Values'].sum():,}"
    )
    
    
    
    
# Step 104: Dataset Statistical Summary

st.divider()

st.header("Dataset Statistical Summary")

st.write(
    "This section displays the statistical summary "
    "of numerical columns."
)

numeric_summary = df.describe()

st.dataframe(
    numeric_summary,
    use_container_width=True
)

st.success("Statistical summary generated successfully!")





# Step 105: Dataset Column Information

st.divider()

st.header("Dataset Column Information")

column_info = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Non-Missing Values": df.count().values,
    "Unique Values": df.nunique().values
})

st.dataframe(
    column_info,
    use_container_width=True
)

st.success("Dataset column information displayed successfully!")






# Step 106: Patient Age Statistics

st.divider()

st.header("Patient Age Statistics")

valid_ages = pd.to_numeric(
    df["AGE"],
    errors="coerce"
)

valid_ages = valid_ages[
    valid_ages.between(0, 120)
].dropna()

if not valid_ages.empty:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Minimum Age",
            f"{valid_ages.min():.0f}"
        )

    with col2:
        st.metric(
            "Maximum Age",
            f"{valid_ages.max():.0f}"
        )

    with col3:
        st.metric(
            "Average Age",
            f"{valid_ages.mean():.1f}"
        )

    st.success("Patient age statistics generated successfully!")

else:
    st.warning("No valid age data available.")
    
    
    
    
    

# # Step 107: Patient Gender Distribution

# st.divider()

# st.header("Patient Gender Distribution")

# gender_counts = df["GENDER"].value_counts()

# gender_percentages = (
#     df["GENDER"].value_counts(normalize=True) * 100
# )

# gender_summary = pd.DataFrame({
#     "Gender": gender_counts.index,
#     "Total Patients": gender_counts.values,
#     "Percentage": [
#         f"{gender_percentages[g]:.2f}%"
#         for g in gender_counts.index
#     ]
# })

# st.dataframe(
#     gender_summary,
#     use_container_width=True
# )

# fig_gender = px.pie(
#     gender_summary,
#     names="Gender",
#     values="Total Patients",
#     title="Male and Female Patient Distribution",
#     hole=0.4
# )

# st.plotly_chart(
#     fig_gender,
#     use_container_width=True
# )

# st.success("Gender distribution displayed successfully!")



# Step 107: Patient Gender Distribution

st.divider()

st.header("Patient Gender Distribution")

# Convert SEX values into Gender names
gender_counts = df["SEX"].map({
    1: "Female",
    2: "Male"
}).value_counts()

gender_percentages = (
    gender_counts / gender_counts.sum() * 100
)

gender_summary = pd.DataFrame({
    "Gender": gender_counts.index,
    "Total Patients": gender_counts.values,
    "Percentage": [
        f"{gender_percentages[g]:.2f}%"
        for g in gender_counts.index
    ]
})

st.dataframe(
    gender_summary,
    use_container_width=True
)

fig_gender = px.pie(
    gender_summary,
    names="Gender",
    values="Total Patients",
    title="Male and Female Patient Distribution",
    hole=0.4
)

st.plotly_chart(
    fig_gender,
    use_container_width=True
)

st.success("Gender distribution displayed successfully!")





# Step 108: Patient Death Status Distribution

st.divider()

st.header("Patient Death Status Distribution")

death_counts = df["DEATH_STATUS"].value_counts()

death_percentages = (
    df["DEATH_STATUS"].value_counts(normalize=True) * 100
)

death_summary = pd.DataFrame({
    "Death Status": death_counts.index,
    "Total Patients": death_counts.values,
    "Percentage": [
        f"{death_percentages[status]:.2f}%"
        for status in death_counts.index
    ]
})

st.dataframe(
    death_summary,
    use_container_width=True
)

fig_death = px.pie(
    death_summary,
    names="Death Status",
    values="Total Patients",
    title="Patient Death Status Distribution",
    hole=0.4
)

st.plotly_chart(
    fig_death,
    use_container_width=True
)

st.success("Death status distribution displayed successfully!")




# Step 109: Patient Type Distribution

st.divider()

st.header("Patient Type Distribution")

patient_type_counts = df["PATIENT_TYPE"].value_counts()

patient_type_summary = pd.DataFrame({
    "Patient Type": patient_type_counts.index.map({
        1: "Outpatient",
        2: "Hospitalized"
    }),
    "Total Patients": patient_type_counts.values
})

st.dataframe(
    patient_type_summary,
    use_container_width=True
)

fig_patient_type = px.bar(
    patient_type_summary,
    x="Patient Type",
    y="Total Patients",
    title="Hospitalized vs Outpatient Patients",
    text="Total Patients"
)

st.plotly_chart(
    fig_patient_type,
    use_container_width=True
)

st.success("Patient type distribution displayed successfully!")




# Step 110: Patient Age Group Distribution

st.divider()

st.header("Patient Age Group Distribution")

age_group_counts = df["AGE_GROUP"].value_counts()

age_group_summary = pd.DataFrame({
    "Age Group": age_group_counts.index,
    "Total Patients": age_group_counts.values
})

st.dataframe(
    age_group_summary,
    use_container_width=True
)

fig_age_group = px.bar(
    age_group_summary,
    x="Age Group",
    y="Total Patients",
    title="Patients by Age Group",
    text="Total Patients"
)

st.plotly_chart(
    fig_age_group,
    use_container_width=True
)

st.success("Age group distribution displayed successfully!")




# Step 110: Patient Age Group Distribution

# st.divider()

# st.header("Patient Age Group Distribution")

# age_group_counts = df["AGE_GROUP"].value_counts()

# age_group_summary = pd.DataFrame({
#     "Age Group": age_group_counts.index,
#     "Total Patients": age_group_counts.values
# })

# st.dataframe(
#     age_group_summary,
#     use_container_width=True
# )

# fig_age_group = px.bar(
#     age_group_summary,
#     x="Age Group",
#     y="Total Patients",
#     title="Patients by Age Group",
#     text="Total Patients"
# )

# # st.plotly_chart(
# #     fig_age_group,
#     use_container_width=True
# # )
# st.plotly_chart(
#     fig_age_group,
#     use_container_width=True
# ,
#     key="age_group_chart"
# )


# st.success("Age group distribution displayed successfully!")

# Step 110
# Step 110: Patient Age Group Distribution

st.divider()

st.header("Patient Age Group Distribution")

# Count Patients by Age Group
age_group_counts = df["AGE_GROUP"].value_counts()

# Create Age Group Summary
age_group_summary = pd.DataFrame({
    "Age Group": age_group_counts.index,
    "Total Patients": age_group_counts.values
})

# Display DataFrame
st.dataframe(
    age_group_summary,
    use_container_width=True
)

# Create Bar Chart
fig_age_group = px.bar(
    age_group_summary,
    x="Age Group",
    y="Total Patients",
    title="Patients by Age Group",
    text="Total Patients"
)

# Display Bar Chart
st.plotly_chart(
    fig_age_group,
    use_container_width=True,
    key="age_group_chart"
)

# Success Message
st.success("Age group distribution displayed successfully!")


# Step 111: Death Analysis by Age Group

st.divider()

st.header("Death Analysis by Age Group")

age_death = pd.crosstab(
    df["AGE_GROUP"],
    df["DEATH_STATUS"]
)

st.subheader("Age Group Death Summary")

st.dataframe(
    age_death,
    use_container_width=True
)

fig_age_death = px.bar(
    age_death,
    barmode="group",
    title="Death Analysis by Age Group",
    labels={
        "value": "Number of Patients",
        "AGE_GROUP": "Age Group",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_age_death,
    use_container_width=True
)

st.success("Age group death analysis completed!")




# # Step 112: Death Analysis by Gender

# st.divider()

# st.header("Death Analysis by Gender")

# gender_death = pd.crosstab(
#     # df["GENDER"],
#     df["SEX"]
#     df["DEATH_STATUS"]
# )

# st.subheader("Gender Death Summary")

# st.dataframe(
#     gender_death,
#     use_container_width=True
# )

# fig_gender_death = px.bar(
#     gender_death,
#     barmode="group",
#     title="Death Analysis by Gender",
#     labels={
#         "value": "Number of Patients",
#         "GENDER": "Gender",
#         "variable": "Death Status"
#     }
# )

# st.plotly_chart(
#     fig_gender_death,
#     use_container_width=True
# )

# st.success("Gender death analysis completed!")



# Step 112: Death Analysis by Gender

st.divider()

st.header("Death Analysis by Gender")

# Convert SEX values into Gender names
gender_labels = df["SEX"].map({
    1: "Female",
    2: "Male"
})

gender_death = pd.crosstab(
    gender_labels,
    df["DEATH_STATUS"]
)

st.subheader("Gender Death Summary")

st.dataframe(
    gender_death,
    use_container_width=True
)

fig_gender_death = px.bar(
    gender_death,
    barmode="group",
    title="Death Analysis by Gender",
    labels={
        "value": "Number of Patients",
        "SEX": "Gender",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_gender_death,
    use_container_width=True
)

st.success("Gender death analysis completed!")





# Step 113: Death Analysis by Patient Type

st.divider()

st.header("Death Analysis by Patient Type")

patient_death = pd.crosstab(
    df["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    }),
    df["DEATH_STATUS"]
)

st.subheader("Patient Type Death Summary")

st.dataframe(
    patient_death,
    use_container_width=True
)

fig_patient_death = px.bar(
    patient_death,
    barmode="group",
    title="Death Analysis by Patient Type",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status",
        "PATIENT_TYPE": "Patient Type"
    }
)

st.plotly_chart(
    fig_patient_death,
    use_container_width=True
,
    key="patient_type_death_chart"
)

st.success("Patient type death analysis completed!")




# Step 114: Death Analysis by Diabetes

st.divider()

st.header("Death Analysis by Diabetes")

diabetes_data = df.copy()

diabetes_data["Diabetes Status"] = diabetes_data["DIABETES"].map({
    1: "Diabetes: Yes",
    2: "Diabetes: No"
})

diabetes_data = diabetes_data.dropna(
    subset=["Diabetes Status", "DEATH_STATUS"]
)

diabetes_death = pd.crosstab(
    diabetes_data["Diabetes Status"],
    diabetes_data["DEATH_STATUS"]
)

st.subheader("Diabetes Death Summary")

st.dataframe(
    diabetes_death,
    use_container_width=True
)

fig_diabetes_death = px.bar(
    diabetes_death,
    barmode="group",
    title="Death Analysis by Diabetes",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status",
        "Diabetes Status": "Diabetes Status"
    }
)

st.plotly_chart(
    fig_diabetes_death,
    use_container_width=True
,
    key="diabetes_death_chart"
)

st.success("Diabetes death analysis completed!")






# Step 115: Death Analysis by Hypertension

st.divider()

st.header("Death Analysis by Hypertension")

hypertension_data = df.copy()

hypertension_data["Hypertension Status"] = (
    hypertension_data["HIPERTENSION"].map({
        1: "Hypertension: Yes",
        2: "Hypertension: No"
    })
)

hypertension_data = hypertension_data.dropna(
    subset=["Hypertension Status", "DEATH_STATUS"]
)

hypertension_death = pd.crosstab(
    hypertension_data["Hypertension Status"],
    hypertension_data["DEATH_STATUS"]
)

st.subheader("Hypertension Death Summary")

st.dataframe(
    hypertension_death,
    use_container_width=True
)

fig_hypertension_death = px.bar(
    hypertension_death,
    barmode="group",
    title="Death Analysis by Hypertension",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_hypertension_death,
    use_container_width=True
,
    key="hypertension_death_chart"
)

st.success("Hypertension death analysis completed!")






# Step 116: Death Analysis by Obesity

st.divider()

st.header("Death Analysis by Obesity")

obesity_data = df.copy()

obesity_data["Obesity Status"] = obesity_data["OBESITY"].map({
    1: "Obesity: Yes",
    2: "Obesity: No"
})

obesity_data = obesity_data.dropna(
    subset=["Obesity Status", "DEATH_STATUS"]
)

obesity_death = pd.crosstab(
    obesity_data["Obesity Status"],
    obesity_data["DEATH_STATUS"]
)

st.subheader("Obesity Death Summary")

st.dataframe(
    obesity_death,
    use_container_width=True
)

fig_obesity_death = px.bar(
    obesity_death,
    barmode="group",
    title="Death Analysis by Obesity",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_obesity_death,
    use_container_width=True
,
    key="obesity_death_chart"
)

st.success("Obesity death analysis completed!")





# Step 117: Death Analysis by Pneumonia

st.divider()

st.header("Death Analysis by Pneumonia")

pneumonia_data = df.copy()

pneumonia_data["Pneumonia Status"] = (
    pneumonia_data["PNEUMONIA"].map({
        1: "Pneumonia: Yes",
        2: "Pneumonia: No"
    })
)

pneumonia_data = pneumonia_data.dropna(
    subset=["Pneumonia Status", "DEATH_STATUS"]
)

pneumonia_death = pd.crosstab(
    pneumonia_data["Pneumonia Status"],
    pneumonia_data["DEATH_STATUS"]
)

st.subheader("Pneumonia Death Summary")

st.dataframe(
    pneumonia_death,
    use_container_width=True
)

fig_pneumonia_death = px.bar(
    pneumonia_death,
    barmode="group",
    title="Death Analysis by Pneumonia",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_pneumonia_death,
    use_container_width=True
,
    key="pneumonia_death_chart"
)

st.success("Pneumonia death analysis completed!")





# Step 118: Death Analysis by Asthma

st.divider()

st.header("Death Analysis by Asthma")

asthma_data = df.copy()

asthma_data["Asthma Status"] = asthma_data["ASTHMA"].map({
    1: "Asthma: Yes",
    2: "Asthma: No"
})

asthma_data = asthma_data.dropna(
    subset=["Asthma Status", "DEATH_STATUS"]
)

asthma_death = pd.crosstab(
    asthma_data["Asthma Status"],
    asthma_data["DEATH_STATUS"]
)

st.subheader("Asthma Death Summary")

st.dataframe(
    asthma_death,
    use_container_width=True
)

fig_asthma_death = px.bar(
    asthma_death,
    barmode="group",
    title="Death Analysis by Asthma",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_asthma_death,
    use_container_width=True
,
    key="asthma_death_chart"
)

st.success("Asthma death analysis completed!")





# Step 119: Death Analysis by COPD

st.divider()

st.header("Death Analysis by COPD")

copd_data = df.copy()

copd_data["COPD Status"] = copd_data["COPD"].map({
    1: "COPD: Yes",
    2: "COPD: No"
})

copd_data = copd_data.dropna(
    subset=["COPD Status", "DEATH_STATUS"]
)

copd_death = pd.crosstab(
    copd_data["COPD Status"],
    copd_data["DEATH_STATUS"]
)

st.subheader("COPD Death Summary")

st.dataframe(
    copd_death,
    use_container_width=True
)

fig_copd_death = px.bar(
    copd_death,
    barmode="group",
    title="Death Analysis by COPD",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_copd_death,
    use_container_width=True
,
    key="copd_death_chart"
)

st.success("COPD death analysis completed!")





# Step 120: Death Analysis by Tobacco

st.divider()

st.header("Death Analysis by Tobacco")

tobacco_data = df.copy()

tobacco_data["Tobacco Status"] = tobacco_data["TOBACCO"].map({
    1: "Tobacco: Yes",
    2: "Tobacco: No"
})

tobacco_data = tobacco_data.dropna(
    subset=["Tobacco Status", "DEATH_STATUS"]
)

tobacco_death = pd.crosstab(
    tobacco_data["Tobacco Status"],
    tobacco_data["DEATH_STATUS"]
)

st.subheader("Tobacco Death Summary")

st.dataframe(
    tobacco_death,
    use_container_width=True
)

fig_tobacco_death = px.bar(
    tobacco_death,
    barmode="group",
    title="Death Analysis by Tobacco",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_tobacco_death,
    use_container_width=True
,
    key="tobacco_death_chart"
)

st.success("Tobacco death analysis completed!")





# Step 121: Death Analysis by Cardiovascular Disease

st.divider()

st.header("Death Analysis by Cardiovascular Disease")

cardio_data = df.copy()

cardio_data["Cardiovascular Status"] = (
    cardio_data["CARDIOVASCULAR"].map({
        1: "Cardiovascular: Yes",
        2: "Cardiovascular: No"
    })
)

cardio_data = cardio_data.dropna(
    subset=["Cardiovascular Status", "DEATH_STATUS"]
)

cardio_death = pd.crosstab(
    cardio_data["Cardiovascular Status"],
    cardio_data["DEATH_STATUS"]
)

st.subheader("Cardiovascular Death Summary")

st.dataframe(
    cardio_death,
    use_container_width=True
)

fig_cardio_death = px.bar(
    cardio_death,
    barmode="group",
    title="Death Analysis by Cardiovascular Disease",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_cardio_death,
    use_container_width=True
,
    key="cardiovascular_death_chart"
)

st.success("Cardiovascular death analysis completed!")




# Step 122: Death Analysis by Kidney Disease

st.divider()

st.header("Death Analysis by Kidney Disease")

renal_data = df.copy()

renal_data["Kidney Disease Status"] = (
    renal_data["RENAL_CHRONIC"].map({
        1: "Kidney Disease: Yes",
        2: "Kidney Disease: No"
    })
)

renal_data = renal_data.dropna(
    subset=["Kidney Disease Status", "DEATH_STATUS"]
)

renal_death = pd.crosstab(
    renal_data["Kidney Disease Status"],
    renal_data["DEATH_STATUS"]
)

st.subheader("Kidney Disease Death Summary")

st.dataframe(
    renal_death,
    use_container_width=True
)

fig_renal_death = px.bar(
    renal_death,
    barmode="group",
    title="Death Analysis by Kidney Disease",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_renal_death,
    use_container_width=True
,
    key="renal_death_chart"
)

st.success("Kidney disease death analysis completed!")





# Step 123: Death Analysis by Other Disease

st.divider()

st.header("Death Analysis by Other Disease")

other_data = df.copy()

other_data["Other Disease Status"] = (
    other_data["OTHER_DISEASE"].map({
        1: "Other Disease: Yes",
        2: "Other Disease: No"
    })
)

other_data = other_data.dropna(
    subset=["Other Disease Status", "DEATH_STATUS"]
)

other_death = pd.crosstab(
    other_data["Other Disease Status"],
    other_data["DEATH_STATUS"]
)

st.subheader("Other Disease Death Summary")

st.dataframe(
    other_death,
    use_container_width=True
)

fig_other_death = px.bar(
    other_death,
    barmode="group",
    title="Death Analysis by Other Disease",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_other_death,
    use_container_width=True
,
    key="other_disease_death_chart"
)

st.success("Other disease death analysis completed!")





# Step 124: Death Analysis by ICU Admission

st.divider()

st.header("Death Analysis by ICU Admission")

icu_data = df.copy()

icu_data["ICU Status"] = icu_data["ICU"].map({
    1: "ICU: Yes",
    2: "ICU: No"
})

icu_data = icu_data.dropna(
    subset=["ICU Status", "DEATH_STATUS"]
)

icu_death = pd.crosstab(
    icu_data["ICU Status"],
    icu_data["DEATH_STATUS"]
)

st.subheader("ICU Death Summary")

st.dataframe(
    icu_death,
    use_container_width=True
)

fig_icu_death = px.bar(
    icu_death,
    barmode="group",
    title="Death Analysis by ICU Admission",
    labels={
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_icu_death,
    use_container_width=True
,
    key="icu_death_chart"
)

st.success("ICU death analysis completed!")




# Step 125: Death Analysis by Medical Unit

st.divider()

st.header("Death Analysis by Medical Unit")

medical_death = pd.crosstab(
    df["MEDICAL_UNIT"],
    df["DEATH_STATUS"]
)

st.subheader("Medical Unit Death Summary")

st.dataframe(
    medical_death,
    use_container_width=True
)

fig_medical_death = px.bar(
    medical_death,
    barmode="group",
    title="Death Analysis by Medical Unit",
    labels={
        "MEDICAL_UNIT": "Medical Unit",
        "value": "Number of Patients",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_medical_death,
    use_container_width=True
,
    key="medical_unit_death_chart"
)

st.success("Medical unit death analysis completed!")



# Step 126: Death Rate by Age Group

st.divider()

st.header("Death Rate by Age Group")

age_death_rate = pd.crosstab(
    df["AGE_GROUP"],
    df["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Age Group Death Rate (%)")

st.dataframe(
    age_death_rate.round(2),
    use_container_width=True
)

fig_age_death_rate = px.bar(
    age_death_rate.reset_index(),
    x="AGE_GROUP",
    y=age_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Age Group (%)",
    labels={
        "AGE_GROUP": "Age Group",
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_age_death_rate,
    use_container_width=True
,
    key="age_death_rate_chart"
)

st.success("Age group death rate analysis completed!")



# # Step 127: Death Rate by Gender

# st.divider()

# st.header("Death Rate by Gender (%)")

# gender_death_rate = pd.crosstab(
#     # df["GENDER"],
#     df["SEX"],
#     df["DEATH_STATUS"],
#     normalize="index"
# ) * 100

# st.subheader("Gender Death Rate Summary")

# st.dataframe(
#     gender_death_rate.round(2),
#     use_container_width=True
# )

# fig_gender_death_rate = px.bar(
#     gender_death_rate.reset_index(),
#     x="GENDER",
#     y=gender_death_rate.columns.tolist(),
#     barmode="group",
#     title="Death Rate by Gender (%)",
#     labels={
#         "GENDER": "Gender",
#         "value": "Percentage (%)",
#         "variable": "Death Status"
#     }
# )

# st.plotly_chart(
#     fig_gender_death_rate,
#     use_container_width=True
# ,
#     key="gender_death_rate_chart"
# )

# st.success("Gender death rate analysis completed!")



# Step 127: Death Rate by Gender

st.divider()

st.header("Death Rate by Gender (%)")

# Convert SEX values into Gender names
gender_labels = df["SEX"].map({
    1: "Female",
    2: "Male"
})

gender_death_rate = pd.crosstab(
    gender_labels,
    df["DEATH_STATUS"],
    normalize="index"
) * 100

gender_death_rate.index.name = "SEX"

st.subheader("Gender Death Rate Summary")

st.dataframe(
    gender_death_rate.round(2),
    use_container_width=True
)

fig_gender_death_rate = px.bar(
    gender_death_rate.reset_index(),
    x="SEX",
    y=gender_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Gender (%)",
    labels={
        "SEX": "Gender",
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_gender_death_rate,
    use_container_width=True,
    key="gender_death_rate_chart"
)

st.success("Gender death rate analysis completed!")




# Step 128: Death Rate by Patient Type

st.divider()

st.header("Death Rate by Patient Type (%)")

patient_type_data = df.copy()

patient_type_data["Patient Type Name"] = (
    patient_type_data["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    })
)

patient_type_death_rate = pd.crosstab(
    patient_type_data["Patient Type Name"],
    patient_type_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Patient Type Death Rate Summary")

st.dataframe(
    patient_type_death_rate.round(2),
    use_container_width=True
)

fig_patient_type_death_rate = px.bar(
    patient_type_death_rate.reset_index(),
    x="Patient Type Name",
    y=patient_type_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Patient Type (%)",
    labels={
        "Patient Type Name": "Patient Type",
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_patient_type_death_rate,
    use_container_width=True
,
    key="patient_type_death_rate_chart"
)

st.success("Patient type death rate analysis completed!")





# Step 129: Death Rate by Diabetes

st.divider()

st.header("Death Rate by Diabetes (%)")

diabetes_rate_data = df.copy()

diabetes_rate_data["Diabetes Status"] = (
    diabetes_rate_data["DIABETES"].map({
        1: "Diabetes: Yes",
        2: "Diabetes: No"
    })
)

diabetes_rate_data = diabetes_rate_data.dropna(
    subset=["Diabetes Status", "DEATH_STATUS"]
)

diabetes_death_rate = pd.crosstab(
    diabetes_rate_data["Diabetes Status"],
    diabetes_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Diabetes Death Rate Summary")

st.dataframe(
    diabetes_death_rate.round(2),
    use_container_width=True
)

fig_diabetes_rate = px.bar(
    diabetes_death_rate.reset_index(),
    x="Diabetes Status",
    y=diabetes_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Diabetes (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_diabetes_rate,
    use_container_width=True
,
    key="diabetes_death_rate_chart"
)

st.success("Diabetes death rate analysis completed!")

# Note: Percentages har Diabetes group ke apne total patients ke hisaab se calculate honge. Yeh descriptive comparison hai, cause-and-effect ka proof nahi.




# Step 130: Death Rate by Hypertension

st.divider()

st.header("Death Rate by Hypertension (%)")

hypertension_rate_data = df.copy()

hypertension_rate_data["Hypertension Status"] = (
    hypertension_rate_data["HIPERTENSION"].map({
        1: "Hypertension: Yes",
        2: "Hypertension: No"
    })
)

hypertension_rate_data = hypertension_rate_data.dropna(
    subset=["Hypertension Status", "DEATH_STATUS"]
)

hypertension_death_rate = pd.crosstab(
    hypertension_rate_data["Hypertension Status"],
    hypertension_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Hypertension Death Rate Summary")

st.dataframe(
    hypertension_death_rate.round(2),
    use_container_width=True
)

fig_hypertension_rate = px.bar(
    hypertension_death_rate.reset_index(),
    x="Hypertension Status",
    y=hypertension_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Hypertension (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_hypertension_rate,
    use_container_width=True
,
    key="hypertension_death_rate_chart"
)

st.success("Hypertension death rate analysis completed!")


# Note: Percentages har Hypertension group ke apne total patients ke hisaab se calculate honge.




# Step 131: Death Rate by Obesity

st.divider()

st.header("Death Rate by Obesity (%)")

obesity_rate_data = df.copy()

obesity_rate_data["Obesity Status"] = (
    obesity_rate_data["OBESITY"].map({
        1: "Obesity: Yes",
        2: "Obesity: No"
    })
)

obesity_rate_data = obesity_rate_data.dropna(
    subset=["Obesity Status", "DEATH_STATUS"]
)

obesity_death_rate = pd.crosstab(
    obesity_rate_data["Obesity Status"],
    obesity_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Obesity Death Rate Summary")

st.dataframe(
    obesity_death_rate.round(2),
    use_container_width=True
)

fig_obesity_rate = px.bar(
    obesity_death_rate.reset_index(),
    x="Obesity Status",
    y=obesity_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Obesity (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_obesity_rate,
    use_container_width=True
,
    key="obesity_death_rate_chart"
)

st.success("Obesity death rate analysis completed!")



# Note: Percentage har Obesity group ke apne total patients ke hisaab se calculate hoga.




# Step 132: Death Rate by Pneumonia

st.divider()

st.header("Death Rate by Pneumonia (%)")

pneumonia_rate_data = df.copy()

pneumonia_rate_data["Pneumonia Status"] = (
    pneumonia_rate_data["PNEUMONIA"].map({
        1: "Pneumonia: Yes",
        2: "Pneumonia: No"
    })
)

pneumonia_rate_data = pneumonia_rate_data.dropna(
    subset=["Pneumonia Status", "DEATH_STATUS"]
)

pneumonia_death_rate = pd.crosstab(
    pneumonia_rate_data["Pneumonia Status"],
    pneumonia_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Pneumonia Death Rate Summary")

st.dataframe(
    pneumonia_death_rate.round(2),
    use_container_width=True
)

fig_pneumonia_rate = px.bar(
    pneumonia_death_rate.reset_index(),
    x="Pneumonia Status",
    y=pneumonia_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Pneumonia (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_pneumonia_rate,
    use_container_width=True
,
    key="pneumonia_death_rate_chart"
)

st.success("Pneumonia death rate analysis completed!")



# Note: Percentage har Pneumonia group ke apne total patients ke hisaab se calculate hoga. Yeh comparison cause-and-effect prove nahi karta.





# Step 133: Death Rate by Asthma

st.divider()

st.header("Death Rate by Asthma (%)")

asthma_rate_data = df.copy()

asthma_rate_data["Asthma Status"] = (
    asthma_rate_data["ASTHMA"].map({
        1: "Asthma: Yes",
        2: "Asthma: No"
    })
)

asthma_rate_data = asthma_rate_data.dropna(
    subset=["Asthma Status", "DEATH_STATUS"]
)

asthma_death_rate = pd.crosstab(
    asthma_rate_data["Asthma Status"],
    asthma_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Asthma Death Rate Summary")

st.dataframe(
    asthma_death_rate.round(2),
    use_container_width=True
)

fig_asthma_rate = px.bar(
    asthma_death_rate.reset_index(),
    x="Asthma Status",
    y=asthma_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Asthma (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_asthma_rate,
    use_container_width=True
,
    key="asthma_death_rate_chart"
)

st.success("Asthma death rate analysis completed!")



# Step 134: Death Rate by COPD

st.divider()

st.header("Death Rate by COPD (%)")

copd_rate_data = df.copy()

copd_rate_data["COPD Status"] = (
    copd_rate_data["COPD"].map({
        1: "COPD: Yes",
        2: "COPD: No"
    })
)

copd_rate_data = copd_rate_data.dropna(
    subset=["COPD Status", "DEATH_STATUS"]
)

copd_death_rate = pd.crosstab(
    copd_rate_data["COPD Status"],
    copd_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("COPD Death Rate Summary")

st.dataframe(
    copd_death_rate.round(2),
    use_container_width=True
)

fig_copd_rate = px.bar(
    copd_death_rate.reset_index(),
    x="COPD Status",
    y=copd_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by COPD (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_copd_rate,
    use_container_width=True
,
    key="copd_death_rate_chart"
)

st.success("COPD death rate analysis completed!")



# Step 135: Death Rate by Tobacco

st.divider()

st.header("Death Rate by Tobacco (%)")

tobacco_rate_data = df.copy()

tobacco_rate_data["Tobacco Status"] = (
    tobacco_rate_data["TOBACCO"].map({
        1: "Tobacco: Yes",
        2: "Tobacco: No"
    })
)

tobacco_rate_data = tobacco_rate_data.dropna(
    subset=["Tobacco Status", "DEATH_STATUS"]
)

tobacco_death_rate = pd.crosstab(
    tobacco_rate_data["Tobacco Status"],
    tobacco_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Tobacco Death Rate Summary")

st.dataframe(
    tobacco_death_rate.round(2),
    use_container_width=True
)

fig_tobacco_rate = px.bar(
    tobacco_death_rate.reset_index(),
    x="Tobacco Status",
    y=tobacco_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Tobacco (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_tobacco_rate,
    use_container_width=True
,
    key="tobacco_death_rate_chart"
)

st.success("Tobacco death rate analysis completed!")




# Step 136: Death Rate by Cardiovascular Disease

st.divider()

st.header("Death Rate by Cardiovascular Disease (%)")

cardio_rate_data = df.copy()

cardio_rate_data["Cardiovascular Status"] = (
    cardio_rate_data["CARDIOVASCULAR"].map({
        1: "Cardiovascular: Yes",
        2: "Cardiovascular: No"
    })
)

cardio_rate_data = cardio_rate_data.dropna(
    subset=["Cardiovascular Status", "DEATH_STATUS"]
)

cardio_death_rate = pd.crosstab(
    cardio_rate_data["Cardiovascular Status"],
    cardio_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Cardiovascular Death Rate Summary")

st.dataframe(
    cardio_death_rate.round(2),
    use_container_width=True
)

fig_cardio_rate = px.bar(
    cardio_death_rate.reset_index(),
    x="Cardiovascular Status",
    y=cardio_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Cardiovascular Disease (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_cardio_rate,
    use_container_width=True
,
    key="cardiovascular_death_rate_chart"
)

st.success("Cardiovascular death rate analysis completed!")




# Step 137: Death Rate by Kidney Disease

st.divider()

st.header("Death Rate by Kidney Disease (%)")

renal_rate_data = df.copy()

renal_rate_data["Kidney Disease Status"] = (
    renal_rate_data["RENAL_CHRONIC"].map({
        1: "Kidney Disease: Yes",
        2: "Kidney Disease: No"
    })
)

renal_rate_data = renal_rate_data.dropna(
    subset=["Kidney Disease Status", "DEATH_STATUS"]
)

renal_death_rate = pd.crosstab(
    renal_rate_data["Kidney Disease Status"],
    renal_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Kidney Disease Death Rate Summary")

st.dataframe(
    renal_death_rate.round(2),
    use_container_width=True
)

fig_renal_rate = px.bar(
    renal_death_rate.reset_index(),
    x="Kidney Disease Status",
    y=renal_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Kidney Disease (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_renal_rate,
    use_container_width=True
,
    key="renal_death_rate_chart"
)

st.success("Kidney disease death rate analysis completed!")



# Step 138: Death Rate by Other Disease

st.divider()

st.header("Death Rate by Other Disease (%)")

other_rate_data = df.copy()

other_rate_data["Other Disease Status"] = (
    other_rate_data["OTHER_DISEASE"].map({
        1: "Other Disease: Yes",
        2: "Other Disease: No"
    })
)

other_rate_data = other_rate_data.dropna(
    subset=["Other Disease Status", "DEATH_STATUS"]
)

other_death_rate = pd.crosstab(
    other_rate_data["Other Disease Status"],
    other_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Other Disease Death Rate Summary")

st.dataframe(
    other_death_rate.round(2),
    use_container_width=True
)

fig_other_rate = px.bar(
    other_death_rate.reset_index(),
    x="Other Disease Status",
    y=other_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Other Disease (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_other_rate,
    use_container_width=True
,
    key="other_disease_death_rate_chart"
)

st.success("Other disease death rate analysis completed!")





# Step 139: Death Rate by ICU Admission

st.divider()

st.header("Death Rate by ICU Admission (%)")

icu_rate_data = df.copy()

icu_rate_data["ICU Status"] = (
    icu_rate_data["ICU"].map({
        1: "ICU: Yes",
        2: "ICU: No"
    })
)

icu_rate_data = icu_rate_data.dropna(
    subset=["ICU Status", "DEATH_STATUS"]
)

icu_death_rate = pd.crosstab(
    icu_rate_data["ICU Status"],
    icu_rate_data["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("ICU Death Rate Summary")

st.dataframe(
    icu_death_rate.round(2),
    use_container_width=True
)

fig_icu_rate = px.bar(
    icu_death_rate.reset_index(),
    x="ICU Status",
    y=icu_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by ICU Admission (%)",
    labels={
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_icu_rate,
    use_container_width=True
,
    key="icu_death_rate_chart"
)

st.success("ICU death rate analysis completed!")




# Step 140: Death Rate by Medical Unit

st.divider()

st.header("Death Rate by Medical Unit (%)")

medical_unit_death_rate = pd.crosstab(
    df["MEDICAL_UNIT"],
    df["DEATH_STATUS"],
    normalize="index"
) * 100

st.subheader("Medical Unit Death Rate Summary")

st.dataframe(
    medical_unit_death_rate.round(2),
    use_container_width=True
)

fig_medical_unit_rate = px.bar(
    medical_unit_death_rate.reset_index(),
    x="MEDICAL_UNIT",
    y=medical_unit_death_rate.columns.tolist(),
    barmode="group",
    title="Death Rate by Medical Unit (%)",
    labels={
        "MEDICAL_UNIT": "Medical Unit",
        "value": "Percentage (%)",
        "variable": "Death Status"
    }
)

st.plotly_chart(
    fig_medical_unit_rate,
    use_container_width=True
,
    key="medical_unit_death_rate_chart"
)

st.success("Medical unit death rate analysis completed!")




# Step 141: Patient Survival Status by Age Group

st.divider()

st.header("Patient Survival Status by Age Group (%)")

age_survival = df[
    df["DEATH_STATUS"] == "No Death Recorded"
].groupby("AGE_GROUP").size()

age_total = df.groupby("AGE_GROUP").size()

age_survival_rate = (
    age_survival / age_total * 100
).fillna(0)

age_survival_summary = pd.DataFrame({
    "Age Group": age_survival_rate.index,
    "No Death Recorded (%)": age_survival_rate.values
})

st.subheader("Age Group Survival Status Summary")

st.dataframe(
    age_survival_summary.round(2),
    use_container_width=True
)

fig_age_survival = px.bar(
    age_survival_summary,
    x="Age Group",
    y="No Death Recorded (%)",
    title="No Death Recorded by Age Group (%)",
    text="No Death Recorded (%)"
)

fig_age_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_age_survival,
    use_container_width=True
,
    key="age_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Age group survival status analysis completed!")





# # Step 142: Patient Survival Status by Gender

# st.divider()

# st.header("Patient Survival Status by Gender (%)")

# gender_survival = df[
#     df["DEATH_STATUS"] == "No Death Recorded"
# # ].groupby("GENDER").size()
# ].groupby("SEX").size()

# # gender_total = df.groupby("GENDER").size()
# gender_total = df.groupby("SEX").size()

# gender_survival_rate = (
#     gender_survival / gender_total * 100
# ).fillna(0)

# gender_survival_summary = pd.DataFrame({
#     "Gender": gender_survival_rate.index,
#     "No Death Recorded (%)": gender_survival_rate.values
# })

# st.subheader("Gender Survival Status Summary")

# st.dataframe(
#     gender_survival_summary.round(2),
#     use_container_width=True
# )

# fig_gender_survival = px.bar(
#     gender_survival_summary,
#     x="Gender",
#     y="No Death Recorded (%)",
#     title="No Death Recorded by Gender (%)",
#     text="No Death Recorded (%)"
# )

# fig_gender_survival.update_traces(
#     texttemplate="%{text:.2f}%",
#     textposition="outside"
# )

# st.plotly_chart(
#     fig_gender_survival,
#     use_container_width=True
# ,
#     key="gender_survival_rate_chart"
# )

# st.info(
#     "'No Death Recorded' means no death date was recorded "
#     "in this dataset. It does not confirm long-term survival."
# )

# st.success("Gender survival status analysis completed!")




# Step 142: Patient Survival Status by Gender

st.divider()

st.header("Patient Survival Status by Gender (%)")

# Convert SEX values into Gender names
gender_labels = df["SEX"].map({
    1: "Female",
    2: "Male"
})

# Calculate Patients with No Death Recorded
gender_survival = gender_labels[
    df["DEATH_STATUS"] == "No Death Recorded"
].value_counts()

# Calculate Total Patients by Gender
gender_total = gender_labels.value_counts()

# Calculate Survival Status Percentage
gender_survival_rate = (
    gender_survival / gender_total * 100
).fillna(0)

gender_survival_summary = pd.DataFrame({
    "Gender": gender_survival_rate.index,
    "No Death Recorded (%)": gender_survival_rate.values
})

st.subheader("Gender Survival Status Summary")

st.dataframe(
    gender_survival_summary.round(2),
    use_container_width=True
)

fig_gender_survival = px.bar(
    gender_survival_summary,
    x="Gender",
    y="No Death Recorded (%)",
    title="No Death Recorded by Gender (%)",
    text="No Death Recorded (%)"
)

fig_gender_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_gender_survival,
    use_container_width=True,
    key="gender_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Gender survival status analysis completed!")






# Step 143: Patient Survival Status by Patient Type

st.divider()

st.header("Patient Survival Status by Patient Type (%)")

survival_patient_data = df.copy()

survival_patient_data["Patient Type Name"] = (
    survival_patient_data["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    })
)

survival_patient_data = survival_patient_data.dropna(
    subset=["Patient Type Name", "DEATH_STATUS"]
)

patient_survival = survival_patient_data[
    survival_patient_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Patient Type Name").size()

patient_total = survival_patient_data.groupby(
    "Patient Type Name"
).size()

patient_survival_rate = (
    patient_survival / patient_total * 100
).fillna(0)

patient_survival_summary = pd.DataFrame({
    "Patient Type": patient_survival_rate.index,
    "No Death Recorded (%)": patient_survival_rate.values
})

st.subheader("Patient Type Survival Status Summary")

st.dataframe(
    patient_survival_summary.round(2),
    use_container_width=True
)

fig_patient_survival = px.bar(
    patient_survival_summary,
    x="Patient Type",
    y="No Death Recorded (%)",
    title="No Death Recorded by Patient Type (%)",
    text="No Death Recorded (%)"
)

fig_patient_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_patient_survival,
    use_container_width=True
,
    key="patient_type_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Patient type survival status analysis completed!")





# Step 144: Patient Survival Status by Diabetes

st.divider()

st.header("Patient Survival Status by Diabetes (%)")

diabetes_survival_data = df.copy()

diabetes_survival_data["Diabetes Status"] = (
    diabetes_survival_data["DIABETES"].map({
        1: "Diabetes: Yes",
        2: "Diabetes: No"
    })
)

diabetes_survival_data = diabetes_survival_data.dropna(
    subset=["Diabetes Status", "DEATH_STATUS"]
)

diabetes_survival = diabetes_survival_data[
    diabetes_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Diabetes Status").size()

diabetes_total = diabetes_survival_data.groupby(
    "Diabetes Status"
).size()

diabetes_survival_rate = (
    diabetes_survival / diabetes_total * 100
).fillna(0)

diabetes_survival_summary = pd.DataFrame({
    "Diabetes Status": diabetes_survival_rate.index,
    "No Death Recorded (%)": diabetes_survival_rate.values
})

st.subheader("Diabetes Survival Status Summary")

st.dataframe(
    diabetes_survival_summary.round(2),
    use_container_width=True
)

fig_diabetes_survival = px.bar(
    diabetes_survival_summary,
    x="Diabetes Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Diabetes (%)",
    text="No Death Recorded (%)"
)

fig_diabetes_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_diabetes_survival,
    use_container_width=True
,
    key="diabetes_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Diabetes survival status analysis completed!")




# Step 145: Patient Survival Status by Hypertension

st.divider()

st.header("Patient Survival Status by Hypertension (%)")

hypertension_survival_data = df.copy()

hypertension_survival_data["Hypertension Status"] = (
    hypertension_survival_data["HIPERTENSION"].map({
        1: "Hypertension: Yes",
        2: "Hypertension: No"
    })
)

hypertension_survival_data = hypertension_survival_data.dropna(
    subset=["Hypertension Status", "DEATH_STATUS"]
)

hypertension_survival = hypertension_survival_data[
    hypertension_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Hypertension Status").size()

hypertension_total = hypertension_survival_data.groupby(
    "Hypertension Status"
).size()

hypertension_survival_rate = (
    hypertension_survival / hypertension_total * 100
).fillna(0)

hypertension_survival_summary = pd.DataFrame({
    "Hypertension Status": hypertension_survival_rate.index,
    "No Death Recorded (%)": hypertension_survival_rate.values
})

st.subheader("Hypertension Survival Status Summary")

st.dataframe(
    hypertension_survival_summary.round(2),
    use_container_width=True
)

fig_hypertension_survival = px.bar(
    hypertension_survival_summary,
    x="Hypertension Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Hypertension (%)",
    text="No Death Recorded (%)"
)

fig_hypertension_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_hypertension_survival,
    use_container_width=True
,
    key="hypertension_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Hypertension survival status analysis completed!")



# Step 146: Patient Survival Status by Obesity

st.divider()

st.header("Patient Survival Status by Obesity (%)")

obesity_survival_data = df.copy()

obesity_survival_data["Obesity Status"] = (
    obesity_survival_data["OBESITY"].map({
        1: "Obesity: Yes",
        2: "Obesity: No"
    })
)

obesity_survival_data = obesity_survival_data.dropna(
    subset=["Obesity Status", "DEATH_STATUS"]
)

obesity_survival = obesity_survival_data[
    obesity_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Obesity Status").size()

obesity_total = obesity_survival_data.groupby(
    "Obesity Status"
).size()

obesity_survival_rate = (
    obesity_survival / obesity_total * 100
).fillna(0)

obesity_survival_summary = pd.DataFrame({
    "Obesity Status": obesity_survival_rate.index,
    "No Death Recorded (%)": obesity_survival_rate.values
})

st.subheader("Obesity Survival Status Summary")

st.dataframe(
    obesity_survival_summary.round(2),
    use_container_width=True
)

fig_obesity_survival = px.bar(
    obesity_survival_summary,
    x="Obesity Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Obesity (%)",
    text="No Death Recorded (%)"
)

fig_obesity_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_obesity_survival,
    use_container_width=True
,
    key="obesity_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Obesity survival status analysis completed!")




# Step 147: Patient Survival Status by Pneumonia

st.divider()

st.header("Patient Survival Status by Pneumonia (%)")

pneumonia_survival_data = df.copy()

pneumonia_survival_data["Pneumonia Status"] = (
    pneumonia_survival_data["PNEUMONIA"].map({
        1: "Pneumonia: Yes",
        2: "Pneumonia: No"
    })
)

pneumonia_survival_data = pneumonia_survival_data.dropna(
    subset=["Pneumonia Status", "DEATH_STATUS"]
)

pneumonia_survival = pneumonia_survival_data[
    pneumonia_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Pneumonia Status").size()

pneumonia_total = pneumonia_survival_data.groupby(
    "Pneumonia Status"
).size()

pneumonia_survival_rate = (
    pneumonia_survival / pneumonia_total * 100
).fillna(0)

pneumonia_survival_summary = pd.DataFrame({
    "Pneumonia Status": pneumonia_survival_rate.index,
    "No Death Recorded (%)": pneumonia_survival_rate.values
})

st.subheader("Pneumonia Survival Status Summary")

st.dataframe(
    pneumonia_survival_summary.round(2),
    use_container_width=True
)

fig_pneumonia_survival = px.bar(
    pneumonia_survival_summary,
    x="Pneumonia Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Pneumonia (%)",
    text="No Death Recorded (%)"
)

fig_pneumonia_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_pneumonia_survival,
    use_container_width=True
,
    key="pneumonia_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Pneumonia survival status analysis completed successfully!")




# Step 148: Patient Survival Status by Asthma

st.divider()

st.header("Patient Survival Status by Asthma (%)")

asthma_survival_data = df.copy()

asthma_survival_data["Asthma Status"] = (
    asthma_survival_data["ASTHMA"].map({
        1: "Asthma: Yes",
        2: "Asthma: No"
    })
)

asthma_survival_data = asthma_survival_data.dropna(
    subset=["Asthma Status", "DEATH_STATUS"]
)

asthma_survival = asthma_survival_data[
    asthma_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Asthma Status").size()

asthma_total = asthma_survival_data.groupby(
    "Asthma Status"
).size()

asthma_survival_rate = (
    asthma_survival / asthma_total * 100
).fillna(0)

asthma_survival_summary = pd.DataFrame({
    "Asthma Status": asthma_survival_rate.index,
    "No Death Recorded (%)": asthma_survival_rate.values
})

st.subheader("Asthma Survival Status Summary")

st.dataframe(
    asthma_survival_summary.round(2),
    use_container_width=True
)

fig_asthma_survival = px.bar(
    asthma_survival_summary,
    x="Asthma Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Asthma (%)",
    text="No Death Recorded (%)"
)

fig_asthma_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_asthma_survival,
    use_container_width=True
,
    key="asthma_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Asthma survival status analysis completed!")




# Step 149: Patient Survival Status by COPD

st.divider()

st.header("Patient Survival Status by COPD (%)")

copd_survival_data = df.copy()

copd_survival_data["COPD Status"] = (
    copd_survival_data["COPD"].map({
        1: "COPD: Yes",
        2: "COPD: No"
    })
)

copd_survival_data = copd_survival_data.dropna(
    subset=["COPD Status", "DEATH_STATUS"]
)

copd_survival = copd_survival_data[
    copd_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("COPD Status").size()

copd_total = copd_survival_data.groupby(
    "COPD Status"
).size()

copd_survival_rate = (
    copd_survival / copd_total * 100
).fillna(0)

copd_survival_summary = pd.DataFrame({
    "COPD Status": copd_survival_rate.index,
    "No Death Recorded (%)": copd_survival_rate.values
})

st.subheader("COPD Survival Status Summary")

st.dataframe(
    copd_survival_summary.round(2),
    use_container_width=True
)

fig_copd_survival = px.bar(
    copd_survival_summary,
    x="COPD Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by COPD (%)",
    text="No Death Recorded (%)"
)

fig_copd_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_copd_survival,
    use_container_width=True
,
    key="copd_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("COPD survival status analysis completed!")







# Step 150: Patient Survival Status by Tobacco

st.divider()

st.header("Patient Survival Status by Tobacco (%)")

tobacco_survival_data = df.copy()

tobacco_survival_data["Tobacco Status"] = (
    tobacco_survival_data["TOBACCO"].map({
        1: "Tobacco: Yes",
        2: "Tobacco: No"
    })
)

tobacco_survival_data = tobacco_survival_data.dropna(
    subset=["Tobacco Status", "DEATH_STATUS"]
)

tobacco_survival = tobacco_survival_data[
    tobacco_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Tobacco Status").size()

tobacco_total = tobacco_survival_data.groupby(
    "Tobacco Status"
).size()

tobacco_survival_rate = (
    tobacco_survival / tobacco_total * 100
).fillna(0)

tobacco_survival_summary = pd.DataFrame({
    "Tobacco Status": tobacco_survival_rate.index,
    "No Death Recorded (%)": tobacco_survival_rate.values
})

st.subheader("Tobacco Survival Status Summary")

st.dataframe(
    tobacco_survival_summary.round(2),
    use_container_width=True
)

fig_tobacco_survival = px.bar(
    tobacco_survival_summary,
    x="Tobacco Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Tobacco (%)",
    text="No Death Recorded (%)"
)

fig_tobacco_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_tobacco_survival,
    use_container_width=True
,
    key="tobacco_survival_rate_chart_150"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Tobacco survival status analysis completed!")




# Step 150: Patient Survival Status by Tobacco

st.divider()

st.header("Patient Survival Status by Tobacco (%)")

tobacco_survival_data = df.copy()

tobacco_survival_data["Tobacco Status"] = (
    tobacco_survival_data["TOBACCO"].map({
        1: "Tobacco: Yes",
        2: "Tobacco: No"
    })
)

tobacco_survival_data = tobacco_survival_data.dropna(
    subset=["Tobacco Status", "DEATH_STATUS"]
)

tobacco_survival = tobacco_survival_data[
    tobacco_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Tobacco Status").size()

tobacco_total = tobacco_survival_data.groupby(
    "Tobacco Status"
).size()

tobacco_survival_rate = (
    tobacco_survival / tobacco_total * 100
).fillna(0)

tobacco_survival_summary = pd.DataFrame({
    "Tobacco Status": tobacco_survival_rate.index,
    "No Death Recorded (%)": tobacco_survival_rate.values
})

st.subheader("Tobacco Survival Status Summary")

st.dataframe(
    tobacco_survival_summary.round(2),
    use_container_width=True
)

fig_tobacco_survival = px.bar(
    tobacco_survival_summary,
    x="Tobacco Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Tobacco (%)",
    text="No Death Recorded (%)"
)

fig_tobacco_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_tobacco_survival,
    use_container_width=True
,
    key="tobacco_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Tobacco survival status analysis completed!") 




# Step 151: Patient Survival Status by Cardiovascular Disease

st.divider()

st.header("Patient Survival Status by Cardiovascular Disease (%)")

cardio_survival_data = df.copy()

cardio_survival_data["Cardiovascular Status"] = (
    cardio_survival_data["CARDIOVASCULAR"].map({
        1: "Cardiovascular: Yes",
        2: "Cardiovascular: No"
    })
)

cardio_survival_data = cardio_survival_data.dropna(
    subset=["Cardiovascular Status", "DEATH_STATUS"]
)

cardio_survival = cardio_survival_data[
    cardio_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Cardiovascular Status").size()

cardio_total = cardio_survival_data.groupby(
    "Cardiovascular Status"
).size()

cardio_survival_rate = (
    cardio_survival / cardio_total * 100
).fillna(0)

cardio_survival_summary = pd.DataFrame({
    "Cardiovascular Status": cardio_survival_rate.index,
    "No Death Recorded (%)": cardio_survival_rate.values
})

st.subheader("Cardiovascular Survival Status Summary")

st.dataframe(
    cardio_survival_summary.round(2),
    use_container_width=True
)

fig_cardio_survival = px.bar(
    cardio_survival_summary,
    x="Cardiovascular Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Cardiovascular Disease (%)",
    text="No Death Recorded (%)"
)

fig_cardio_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_cardio_survival,
    use_container_width=True
,
    key="cardiovascular_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Cardiovascular survival status analysis completed!")




# Step 152: Patient Survival Status by Kidney Disease

st.divider()

st.header("Patient Survival Status by Kidney Disease (%)")

renal_survival_data = df.copy()

renal_survival_data["Kidney Disease Status"] = (
    renal_survival_data["RENAL_CHRONIC"].map({
        1: "Kidney Disease: Yes",
        2: "Kidney Disease: No"
    })
)

renal_survival_data = renal_survival_data.dropna(
    subset=["Kidney Disease Status", "DEATH_STATUS"]
)

renal_survival = renal_survival_data[
    renal_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Kidney Disease Status").size()

renal_total = renal_survival_data.groupby(
    "Kidney Disease Status"
).size()

renal_survival_rate = (
    renal_survival / renal_total * 100
).fillna(0)

renal_survival_summary = pd.DataFrame({
    "Kidney Disease Status": renal_survival_rate.index,
    "No Death Recorded (%)": renal_survival_rate.values
})

st.subheader("Kidney Disease Survival Status Summary")

st.dataframe(
    renal_survival_summary.round(2),
    use_container_width=True
)

fig_renal_survival = px.bar(
    renal_survival_summary,
    x="Kidney Disease Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Kidney Disease (%)",
    text="No Death Recorded (%)"
)

fig_renal_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_renal_survival,
    use_container_width=True
,
    key="renal_survival_rate_chart"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Kidney disease survival status analysis completed!")




# Step 153: Patient Survival Status by Other Disease

st.divider()

st.header("Patient Survival Status by Other Disease (%)")

other_survival_data = df.copy()

other_survival_data["Other Disease Status"] = (
    other_survival_data["OTHER_DISEASE"].map({
        1: "Other Disease: Yes",
        2: "Other Disease: No"
    })
)

other_survival_data = other_survival_data.dropna(
    subset=["Other Disease Status", "DEATH_STATUS"]
)

other_survival = other_survival_data[
    other_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("Other Disease Status").size()

other_total = other_survival_data.groupby(
    "Other Disease Status"
).size()

other_survival_rate = (
    other_survival / other_total * 100
).fillna(0)

other_survival_summary = pd.DataFrame({
    "Other Disease Status": other_survival_rate.index,
    "No Death Recorded (%)": other_survival_rate.values
})

st.subheader("Other Disease Survival Status Summary")

st.dataframe(
    other_survival_summary.round(2),
    use_container_width=True
)

fig_other_survival = px.bar(
    other_survival_summary,
    x="Other Disease Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by Other Disease (%)",
    text="No Death Recorded (%)"
)

fig_other_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_other_survival,
    use_container_width=True
,
    key="other_disease_survival_rate_chart_153"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Other disease survival status analysis completed!")




# Step 154: Patient Survival Status by ICU Admission

st.divider()

st.header("Patient Survival Status by ICU Admission (%)")

icu_survival_data = df.copy()

icu_survival_data["ICU Status"] = (
    icu_survival_data["ICU"].map({
        1: "ICU: Yes",
        2: "ICU: No"
    })
)

icu_survival_data = icu_survival_data.dropna(
    subset=["ICU Status", "DEATH_STATUS"]
)

icu_survival = icu_survival_data[
    icu_survival_data["DEATH_STATUS"] == "No Death Recorded"
].groupby("ICU Status").size()

icu_total = icu_survival_data.groupby(
    "ICU Status"
).size()

icu_survival_rate = (
    icu_survival / icu_total * 100
).fillna(0)

icu_survival_summary = pd.DataFrame({
    "ICU Status": icu_survival_rate.index,
    "No Death Recorded (%)": icu_survival_rate.values
})

st.subheader("ICU Survival Status Summary")

st.dataframe(
    icu_survival_summary.round(2),
    use_container_width=True
)

fig_icu_survival = px.bar(
    icu_survival_summary,
    x="ICU Status",
    y="No Death Recorded (%)",
    title="No Death Recorded by ICU Admission (%)",
    text="No Death Recorded (%)"
)

fig_icu_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_icu_survival,
    use_container_width=True
,
    key="icu_survival_rate_chart_154"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("ICU survival status analysis completed!")





# Step 155: Patient Survival Status by Medical Unit

st.divider()

st.header("Patient Survival Status by Medical Unit (%)")

medical_survival = df[
    df["DEATH_STATUS"] == "No Death Recorded"
].groupby("MEDICAL_UNIT").size()

medical_total = df.groupby("MEDICAL_UNIT").size()

medical_survival_rate = (
    medical_survival / medical_total * 100
).fillna(0)

medical_survival_summary = pd.DataFrame({
    "Medical Unit": medical_survival_rate.index,
    "No Death Recorded (%)": medical_survival_rate.values
})

st.subheader("Medical Unit Survival Status Summary")

st.dataframe(
    medical_survival_summary.round(2),
    use_container_width=True
)

fig_medical_survival = px.bar(
    medical_survival_summary,
    x="Medical Unit",
    y="No Death Recorded (%)",
    title="No Death Recorded by Medical Unit (%)",
    text="No Death Recorded (%)"
)

fig_medical_survival.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_medical_survival,
    use_container_width=True
,
    key="medical_unit_survival_rate_chart_155"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in this dataset. It does not confirm long-term survival."
)

st.success("Medical unit survival status analysis completed!")




# Step 156: Overall Patient Outcome Summary

st.divider()

st.header("Overall Patient Outcome Summary")

total_patients = len(df)

death_recorded = (
    df["DEATH_STATUS"] == "Death Recorded"
).sum()

no_death_recorded = (
    df["DEATH_STATUS"] == "No Death Recorded"
).sum()

death_percentage = (
    death_recorded / total_patients * 100
)

no_death_percentage = (
    no_death_recorded / total_patients * 100
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Patients",
        f"{total_patients:,}"
    )

with col2:
    st.metric(
        "Death Recorded",
        f"{death_recorded:,}",
        f"{death_percentage:.2f}%"
    )

with col3:
    st.metric(
        "No Death Recorded",
        f"{no_death_recorded:,}",
        f"{no_death_percentage:.2f}%"
    )

outcome_summary = pd.DataFrame({
    "Patient Outcome": [
        "Death Recorded",
        "No Death Recorded"
    ],
    "Total Patients": [
        death_recorded,
        no_death_recorded
    ],
    "Percentage": [
        death_percentage,
        no_death_percentage
    ]
})

st.subheader("Patient Outcome Table")

st.dataframe(
    outcome_summary.round(2),
    use_container_width=True
)

fig_outcome = px.pie(
    outcome_summary,
    names="Patient Outcome",
    values="Total Patients",
    title="Overall Patient Outcome Distribution",
    hole=0.4
)

st.plotly_chart(
    fig_outcome,
    use_container_width=True
,
    key="overall_patient_outcome_chart_156"
)

st.info(
    "'No Death Recorded' means no death date was recorded "
    "in the dataset. It does not necessarily confirm recovery."
)

st.success("Overall patient outcome summary completed!")




# Step 157: Patient Health Conditions Summary

st.divider()

st.header("Patient Health Conditions Summary")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

health_summary = []

for column, condition in health_columns.items():

    yes_count = (df[column] == 1).sum()
    no_count = (df[column] == 2).sum()

    health_summary.append({
        "Health Condition": condition,
        "Yes": yes_count,
        "No": no_count
    })

health_summary_df = pd.DataFrame(health_summary)

st.subheader("Health Conditions Table")

st.dataframe(
    health_summary_df,
    use_container_width=True
)

fig_health_summary = px.bar(
    health_summary_df,
    x="Health Condition",
    y=["Yes", "No"],
    barmode="group",
    title="Patient Health Conditions Overview",
    labels={
        "value": "Number of Patients",
        "variable": "Condition Status"
    }
)

st.plotly_chart(
    fig_health_summary,
    use_container_width=True
,
    key="health_conditions_summary_chart_157"
)

st.success("Patient health conditions summary completed!")





# Step 158: Health Conditions Percentage Analysis

st.divider()

st.header("Health Conditions Percentage Analysis")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

health_percentage = []

for column, condition in health_columns.items():

    valid_data = df[column][df[column].isin([1, 2])]

    total = len(valid_data)

    yes_count = (valid_data == 1).sum()
    no_count = (valid_data == 2).sum()

    if total > 0:
        yes_percentage = (yes_count / total) * 100
        no_percentage = (no_count / total) * 100
    else:
        yes_percentage = 0
        no_percentage = 0

    health_percentage.append({
        "Health Condition": condition,
        "Yes (%)": round(yes_percentage, 2),
        "No (%)": round(no_percentage, 2)
    })

health_percentage_df = pd.DataFrame(health_percentage)

st.subheader("Health Conditions Percentage Table")

st.dataframe(
    health_percentage_df,
    use_container_width=True
)

fig_health_percentage = px.bar(
    health_percentage_df,
    x="Health Condition",
    y=["Yes (%)", "No (%)"],
    barmode="group",
    title="Health Conditions Percentage Comparison",
    labels={
        "value": "Percentage (%)",
        "variable": "Condition Status"
    }
)

st.plotly_chart(
    fig_health_percentage,
    use_container_width=True
,
    key="health_percentage_chart_158"
)

st.success("Health conditions percentage analysis completed!")




# Step 159: Top 5 Health Conditions Analysis

st.divider()

st.header("Top 5 Health Conditions Analysis")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

condition_counts = []

for column, condition in health_columns.items():

    yes_count = (df[column] == 1).sum()

    condition_counts.append({
        "Health Condition": condition,
        "Patients": yes_count
    })

condition_df = pd.DataFrame(condition_counts)

top_5_conditions = (
    condition_df
    .sort_values(by="Patients", ascending=False)
    .head(5)
)

st.subheader("Top 5 Health Conditions")

st.dataframe(
    top_5_conditions,
    use_container_width=True
)

fig_top_conditions = px.bar(
    top_5_conditions,
    x="Health Condition",
    y="Patients",
    title="Top 5 Most Recorded Health Conditions",
    text="Patients"
)

fig_top_conditions.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig_top_conditions,
    use_container_width=True
,
    key="top_5_health_conditions_chart_159"
)

st.success("Top 5 health conditions analysis completed!")





# Step 160: Top 5 Health Conditions by Death Recorded

st.divider()

st.header("Top 5 Health Conditions by Death Recorded")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

death_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
]

death_condition_counts = []

for column, condition in health_columns.items():

    yes_count = (death_data[column] == 1).sum()

    death_condition_counts.append({
        "Health Condition": condition,
        "Patients": yes_count
    })

death_condition_df = pd.DataFrame(
    death_condition_counts
)

top_5_death_conditions = (
    death_condition_df
    .sort_values(by="Patients", ascending=False)
    .head(5)
)

st.subheader("Top 5 Conditions in Death-Recorded Records")

st.dataframe(
    top_5_death_conditions,
    use_container_width=True
)

fig_top_death_conditions = px.bar(
    top_5_death_conditions,
    x="Health Condition",
    y="Patients",
    title="Top 5 Health Conditions in Death-Recorded Records",
    text="Patients"
)

fig_top_death_conditions.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig_top_death_conditions,
    use_container_width=True
,
    key="top_5_death_conditions_chart_160"
)

st.info(
    "These are counts of recorded conditions among records "
    "with a death date. They do not prove that a condition "
    "caused the death."
)

st.success("Top 5 death-recorded health conditions analysis completed!")




# Step 161: Top 5 Health Conditions by No Death Recorded

st.divider()

st.header("Top 5 Health Conditions by No Death Recorded")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

no_death_data = df[
    df["DEATH_STATUS"] == "No Death Recorded"
]

no_death_condition_counts = []

for column, condition in health_columns.items():

    yes_count = (
        no_death_data[column] == 1
    ).sum()

    no_death_condition_counts.append({
        "Health Condition": condition,
        "Patients": yes_count
    })

no_death_condition_df = pd.DataFrame(
    no_death_condition_counts
)

top_5_no_death_conditions = (
    no_death_condition_df
    .sort_values(
        by="Patients",
        ascending=False
    )
    .head(5)
)

st.subheader("Top 5 Conditions in No-Death-Recorded Records")

st.dataframe(
    top_5_no_death_conditions,
    use_container_width=True
)

fig_top_no_death = px.bar(
    top_5_no_death_conditions,
    x="Health Condition",
    y="Patients",
    title="Top 5 Health Conditions in No-Death-Recorded Records",
    text="Patients"
)

fig_top_no_death.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig_top_no_death,
    use_container_width=True
,
    key="top_5_no_death_conditions_chart_161"
)

st.info(
    "These counts show recorded health conditions among "
    "records with no death date. They do not confirm recovery."
)

st.success(
    "Top 5 no-death-recorded health conditions analysis completed!"
)



# Step 162: Health Conditions Death Rate Comparison

st.divider()

st.header("Health Conditions Death Rate Comparison (%)")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

health_death_rates = []

for column, condition in health_columns.items():

    valid_data = df[
        df[column].isin([1, 2])
    ]

    yes_data = valid_data[
        valid_data[column] == 1
    ]

    total = len(yes_data)

    death_count = (
        yes_data["DEATH_STATUS"] == "Death Recorded"
    ).sum()

    if total > 0:
        death_rate = (death_count / total) * 100
    else:
        death_rate = 0

    health_death_rates.append({
        "Health Condition": condition,
        "Patients with Condition": total,
        "Death Recorded": death_count,
        "Death Rate (%)": round(death_rate, 2)
    })

health_death_rate_df = pd.DataFrame(
    health_death_rates
)

health_death_rate_df = health_death_rate_df.sort_values(
    by="Death Rate (%)",
    ascending=False
)

st.subheader("Health Conditions Death Rate Table")

st.dataframe(
    health_death_rate_df,
    use_container_width=True
)

fig_health_death_rate = px.bar(
    health_death_rate_df,
    x="Health Condition",
    y="Death Rate (%)",
    title="Death Rate by Health Condition (%)",
    text="Death Rate (%)"
)

fig_health_death_rate.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_health_death_rate,
    use_container_width=True
,
    key="health_conditions_death_rate_chart_162"
)

st.info(
    "These percentages describe records in this dataset. "
    "They do not prove that a health condition caused death."
)

st.success("Health conditions death rate comparison completed!")




# Step 163: Death Rate With vs Without Health Conditions

st.divider()

st.header("Death Rate: With vs Without Health Conditions")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

comparison_results = []

for column, condition in health_columns.items():

    valid_data = df[
        df[column].isin([1, 2])
    ].copy()

    for value, status in [
        (1, "With Condition"),
        (2, "Without Condition")
    ]:

        group_data = valid_data[
            valid_data[column] == value
        ]

        total_patients = len(group_data)

        death_count = (
            group_data["DEATH_STATUS"] == "Death Recorded"
        ).sum()

        if total_patients > 0:
            death_rate = (
                death_count / total_patients
            ) * 100
        else:
            death_rate = 0

        comparison_results.append({
            "Health Condition": condition,
            "Condition Status": status,
            "Total Patients": total_patients,
            "Death Recorded": death_count,
            "Death Rate (%)": round(death_rate, 2)
        })

comparison_df = pd.DataFrame(comparison_results)

st.subheader("Death Rate Comparison Table")

st.dataframe(
    comparison_df,
    use_container_width=True
)

fig_condition_comparison = px.bar(
    comparison_df,
    x="Health Condition",
    y="Death Rate (%)",
    color="Condition Status",
    barmode="group",
    title="Death Rate With vs Without Health Conditions",
    text="Death Rate (%)"
)

fig_condition_comparison.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_condition_comparison,
    use_container_width=True
,
    key="health_condition_comparison_chart_163"
)

st.info(
    "This chart compares recorded percentages in the dataset. "
    "It does not establish that a health condition caused death."
)

st.success(
    "Health condition death rate comparison completed!"
)



# Step 164: Top 5 Medical Units by Death Recorded

st.divider()

st.header("Top 5 Medical Units by Death Recorded")

medical_death_counts = (
    df[df["DEATH_STATUS"] == "Death Recorded"]
    ["MEDICAL_UNIT"]
    .value_counts()
    .head(5)
)

top_5_medical_death = pd.DataFrame({
    "Medical Unit": medical_death_counts.index,
    "Death Recorded": medical_death_counts.values
})

st.subheader("Top 5 Medical Units Table")

st.dataframe(
    top_5_medical_death,
    use_container_width=True
)

fig_top_medical_death = px.bar(
    top_5_medical_death,
    x="Medical Unit",
    y="Death Recorded",
    title="Top 5 Medical Units by Death Recorded",
    text="Death Recorded"
)

fig_top_medical_death.update_traces(
    textposition="outside"
)

st.plotly_chart(
    fig_top_medical_death,
    use_container_width=True
,
    key="top_5_medical_death_chart_164"
)

st.info(
    "This chart shows the number of death-recorded records "
    "in each medical unit. It does not compare death rates."
)

st.success(
    "Top 5 medical units analysis completed!"
)



# Step 165: Top 5 Medical Units by Death Rate

st.divider()

st.header("Top 5 Medical Units by Death Rate (%)")

medical_unit_rates = pd.crosstab(
    df["MEDICAL_UNIT"],
    df["DEATH_STATUS"],
    normalize="index"
) * 100

if "Death Recorded" in medical_unit_rates.columns:

    medical_unit_rates = medical_unit_rates.sort_values(
        by="Death Recorded",
        ascending=False
    )

    top_5_medical_rates = (
        medical_unit_rates
        .head(5)
        .reset_index()
    )

    st.subheader("Top 5 Medical Units Death Rate Table")

    st.dataframe(
        top_5_medical_rates.round(2),
        use_container_width=True
    )

    fig_top_medical_rates = px.bar(
        top_5_medical_rates,
        x="MEDICAL_UNIT",
        y="Death Recorded",
        title="Top 5 Medical Units by Death Rate (%)",
        text="Death Recorded"
    )

    fig_top_medical_rates.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig_top_medical_rates,
        use_container_width=True
    ,
        key="top_5_medical_death_rate_chart_165"
    )

    st.success(
        "Top 5 medical unit death rate analysis completed!"
    )

else:
    st.warning("Death Recorded data is not available.")

st.info(
    "Death rate is calculated within each medical unit. "
    "These are dataset percentages, not proof of causation."
)



# Step 166: Patient Age Group vs Health Conditions

st.divider()

st.header("Patient Age Group vs Health Conditions")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

age_health_results = []

for column, condition in health_columns.items():

    for age_group in df["AGE_GROUP"].dropna().unique():

        group_data = df[
            (df["AGE_GROUP"] == age_group) &
            (df[column] == 1)
        ]

        age_health_results.append({
            "Age Group": age_group,
            "Health Condition": condition,
            "Patients": len(group_data)
        })

age_health_df = pd.DataFrame(age_health_results)

st.subheader("Age Group Health Conditions Table")

st.dataframe(
    age_health_df,
    use_container_width=True
)

fig_age_health = px.bar(
    age_health_df,
    x="Age Group",
    y="Patients",
    color="Health Condition",
    barmode="group",
    title="Health Conditions Across Age Groups"
)

st.plotly_chart(
    fig_age_health,
    use_container_width=True
,
    key="age_group_health_conditions_chart_166"
)

st.success(
    "Age group health conditions analysis completed!"
)


# # Step 167: Gender vs Health Conditions Analysis

# st.divider()

# st.header("Gender vs Health Conditions Analysis")

# health_columns = {
#     "DIABETES": "Diabetes",
#     "HIPERTENSION": "Hypertension",
#     "OBESITY": "Obesity",
#     "PNEUMONIA": "Pneumonia",
#     "ASTHMA": "Asthma",
#     "COPD": "COPD",
#     "TOBACCO": "Tobacco",
#     "CARDIOVASCULAR": "Cardiovascular Disease",
#     "RENAL_CHRONIC": "Kidney Disease",
#     "OTHER_DISEASE": "Other Disease"
# }

# gender_health_results = []

# for column, condition in health_columns.items():

#     for gender in df["GENDER"].dropna().unique():

#         group_data = df[
#             (df["GENDER"] == gender) &
#             (df[column] == 1)
#         ]

#         gender_health_results.append({
#             "Gender": gender,
#             "Health Condition": condition,
#             "Patients": len(group_data)
#         })

# gender_health_df = pd.DataFrame(
#     gender_health_results
# )

# st.subheader("Gender Health Conditions Table")

# st.dataframe(
#     gender_health_df,
#     use_container_width=True
# )

# fig_gender_health = px.bar(
#     gender_health_df,
#     x="Health Condition",
#     y="Patients",
#     color="Gender",
#     barmode="group",
#     title="Health Conditions Comparison by Gender"
# )

# st.plotly_chart(
#     fig_gender_health,
#     use_container_width=True
# ,
#     key="gender_health_conditions_chart_167"
# )

# st.success(
#     "Gender health conditions analysis completed!"
# )




# Step 167: Gender vs Health Conditions Analysis

st.divider()

st.header("Gender vs Health Conditions Analysis")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

gender_health_results = []

# Convert SEX values into Gender names
gender_labels = df["SEX"].map({
    1: "Female",
    2: "Male"
})

for column, condition in health_columns.items():

    for gender in gender_labels.dropna().unique():

        group_data = df[
            (gender_labels == gender) &
            (df[column] == 1)
        ]

        gender_health_results.append({
            "Gender": gender,
            "Health Condition": condition,
            "Patients": len(group_data)
        })

gender_health_df = pd.DataFrame(
    gender_health_results
)

st.subheader("Gender Health Conditions Table")

st.dataframe(
    gender_health_df,
    use_container_width=True
)

fig_gender_health = px.bar(
    gender_health_df,
    x="Health Condition",
    y="Patients",
    color="Gender",
    barmode="group",
    title="Health Conditions Comparison by Gender"
)

st.plotly_chart(
    fig_gender_health,
    use_container_width=True,
    key="gender_health_conditions_chart_167"
)

st.success(
    "Gender health conditions analysis completed!"
)






# Step 168: Patient Type vs Health Conditions Analysis

st.divider()

st.header("Patient Type vs Health Conditions Analysis")

health_columns = {
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "PNEUMONIA": "Pneumonia",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular Disease",
    "RENAL_CHRONIC": "Kidney Disease",
    "OTHER_DISEASE": "Other Disease"
}

patient_health_results = []

patient_type_names = {
    1: "Outpatient",
    2: "Hospitalized"
}

for column, condition in health_columns.items():

    for patient_type, type_name in patient_type_names.items():

        group_data = df[
            (df["PATIENT_TYPE"] == patient_type) &
            (df[column] == 1)
        ]

        patient_health_results.append({
            "Patient Type": type_name,
            "Health Condition": condition,
            "Patients": len(group_data)
        })

patient_health_df = pd.DataFrame(
    patient_health_results
)

st.subheader("Patient Type Health Conditions Table")

st.dataframe(
    patient_health_df,
    use_container_width=True
)

fig_patient_health = px.bar(
    patient_health_df,
    x="Health Condition",
    y="Patients",
    color="Patient Type",
    barmode="group",
    title="Health Conditions by Patient Type"
)

st.plotly_chart(
    fig_patient_health,
    use_container_width=True
,
    key="patient_type_health_conditions_chart_168"
)

st.success(
    "Patient type health conditions analysis completed!"
)



# # Step 169: Age Group vs Death Rate by Gender

# st.divider()

# st.header("Age Group Death Rate by Gender (%)")

# age_gender_data = pd.crosstab(
#     [
#         df["AGE_GROUP"],
#         df["GENDER"]
#     ],
#     df["DEATH_STATUS"],
#     normalize="index"
# ) * 100

# if "Death Recorded" in age_gender_data.columns:

#     age_gender_rate = (
#         age_gender_data["Death Recorded"]
#         .reset_index()
#     )

#     age_gender_rate.rename(
#         columns={
#             "Death Recorded": "Death Rate (%)"
#         },
#         inplace=True
#     )

#     st.subheader("Age Group and Gender Death Rate Table")

#     st.dataframe(
#         age_gender_rate.round(2),
#         use_container_width=True
#     )

#     fig_age_gender_rate = px.bar(
#         age_gender_rate,
#         x="AGE_GROUP",
#         y="Death Rate (%)",
#         color="GENDER",
#         barmode="group",
#         title="Death Rate by Age Group and Gender (%)",
#         text="Death Rate (%)"
#     )

#     fig_age_gender_rate.update_traces(
#         texttemplate="%{text:.2f}%",
#         textposition="outside"
#     )

#     st.plotly_chart(
#         fig_age_gender_rate,
#         use_container_width=True
#     ,
#         key="age_gender_death_rate_chart_169"
#     )

#     st.success(
#         "Age group and gender death rate analysis completed!"
#     )

# else:
#     st.warning("Death Recorded data is not available.")

# st.info(
#     "These percentages describe records in the dataset "
#     "and do not establish the cause of death."
# )





# Step 169: Age Group vs Death Rate by Gender

st.divider()

st.header("Age Group Death Rate by Gender (%)")

# Convert SEX values into Gender names
gender_labels = df["SEX"].map({
    1: "Female",
    2: "Male"
})

age_gender_data = pd.crosstab(
    [
        df["AGE_GROUP"],
        gender_labels
    ],
    df["DEATH_STATUS"],
    normalize="index"
) * 100

if "Death Recorded" in age_gender_data.columns:

    age_gender_rate = age_gender_data["Death Recorded"]

    age_gender_rate.index.names = ["AGE_GROUP", "Gender"]

    age_gender_rate = age_gender_rate.reset_index()

    age_gender_rate.rename(
        columns={
            "Death Recorded": "Death Rate (%)"
        },
        inplace=True
    )

    st.subheader("Age Group and Gender Death Rate Table")

    st.dataframe(
        age_gender_rate.round(2),
        use_container_width=True
    )

    fig_age_gender_rate = px.bar(
        age_gender_rate,
        x="AGE_GROUP",
        y="Death Rate (%)",
        color="Gender",
        barmode="group",
        title="Death Rate by Age Group and Gender (%)",
        text="Death Rate (%)"
    )

    fig_age_gender_rate.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig_age_gender_rate,
        use_container_width=True,
        key="age_gender_death_rate_chart_169"
    )

    st.success(
        "Age group and gender death rate analysis completed!"
    )

else:
    st.warning("Death Recorded data is not available.")

st.info(
    "These percentages describe records in the dataset "
    "and do not establish the cause of death."
)






# Step 170: Age Group vs Death Rate by Patient Type

st.divider()

st.header("Age Group Death Rate by Patient Type (%)")

age_patient_data = df.copy()

age_patient_data["Patient Type Name"] = (
    age_patient_data["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    })
)

age_patient_data = age_patient_data.dropna(
    subset=["AGE_GROUP", "Patient Type Name", "DEATH_STATUS"]
)

age_patient_rate = pd.crosstab(
    [
        age_patient_data["AGE_GROUP"],
        age_patient_data["Patient Type Name"]
    ],
    age_patient_data["DEATH_STATUS"],
    normalize="index"
) * 100

if "Death Recorded" in age_patient_rate.columns:

    age_patient_rate = (
        age_patient_rate["Death Recorded"]
        .reset_index()
    )

    age_patient_rate.rename(
        columns={
            "Death Recorded": "Death Rate (%)"
        },
        inplace=True
    )

    st.subheader("Age Group Patient Type Death Rate Table")

    st.dataframe(
        age_patient_rate.round(2),
        use_container_width=True
    )

    fig_age_patient_rate = px.bar(
        age_patient_rate,
        x="AGE_GROUP",
        y="Death Rate (%)",
        color="Patient Type Name",
        barmode="group",
        title="Death Rate by Age Group and Patient Type (%)",
        text="Death Rate (%)"
    )

    fig_age_patient_rate.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig_age_patient_rate,
        use_container_width=True
    ,
        key="age_patient_type_death_rate_chart_170"
    )

    st.success(
        "Age group and patient type death rate analysis completed!"
    )

else:
    st.warning("Death Recorded data is not available.")

st.info(
    "These percentages describe records in the dataset. "
    "They do not establish that hospitalization caused death."
)



# # Step 171: Patient Age Group vs Gender Distribution

# st.divider()

# st.header("Patient Age Group vs Gender Distribution")

# age_gender_counts = pd.crosstab(
#     df["AGE_GROUP"],
#     df["GENDER"]
# )

# age_gender_percentages = (
#     pd.crosstab(
#         df["AGE_GROUP"],
#         df["GENDER"],
#         normalize="index"
#     ) * 100
# )

# st.subheader("Age Group Gender Count")

# st.dataframe(
#     age_gender_counts,
#     use_container_width=True
# )

# st.subheader("Age Group Gender Percentage (%)")

# st.dataframe(
#     age_gender_percentages.round(2),
#     use_container_width=True
# )

# fig_age_gender_distribution = px.bar(
#     age_gender_counts.reset_index(),
#     x="AGE_GROUP",
#     y=age_gender_counts.columns.tolist(),
#     barmode="group",
#     title="Male and Female Patients by Age Group",
#     labels={
#         "AGE_GROUP": "Age Group",
#         "value": "Number of Patients",
#         "variable": "Gender"
#     }
# )

# st.plotly_chart(
#     fig_age_gender_distribution,
#     use_container_width=True
# ,
#     key="age_gender_distribution_chart_171"
# )

# st.success(
#     "Age group gender distribution analysis completed!"
# )




# Step 171: Patient Age Group vs Gender Distribution

st.divider()

st.header("Patient Age Group vs Gender Distribution")

# Convert SEX values into Gender names
gender_labels = df["SEX"].map({
    1: "Female",
    2: "Male"
})

age_gender_counts = pd.crosstab(
    df["AGE_GROUP"],
    gender_labels
)

age_gender_counts = age_gender_counts.reindex(
    columns=["Female", "Male"],
    fill_value=0
)

age_gender_percentages = (
    pd.crosstab(
        df["AGE_GROUP"],
        gender_labels,
        normalize="index"
    ) * 100
)

st.subheader("Age Group Gender Count")

st.dataframe(
    age_gender_counts,
    use_container_width=True
)

st.subheader("Age Group Gender Percentage (%)")

st.dataframe(
    age_gender_percentages.round(2),
    use_container_width=True
)

fig_age_gender_distribution = px.bar(
    age_gender_counts.reset_index(),
    x="AGE_GROUP",
    y=["Female", "Male"],
    barmode="group",
    title="Male and Female Patients by Age Group",
    labels={
        "AGE_GROUP": "Age Group",
        "value": "Number of Patients",
        "variable": "Gender"
    }
)

st.plotly_chart(
    fig_age_gender_distribution,
    use_container_width=True,
    key="age_gender_distribution_chart_171"
)

st.success(
    "Age group gender distribution analysis completed!"
)







# # Step 172: Patient Age Group vs Patient Type Distribution

# st.divider()

# st.header("Patient Age Group vs Patient Type Distribution")

# age_patient_data = df.copy()

# age_patient_data["Patient Type Name"] = (
#     age_patient_data["PATIENT_TYPE"].map({
#         1: "Outpatient",
#         2: "Hospitalized"
#     })
# )

# age_patient_data = age_patient_data.dropna(
#     subset=["AGE_GROUP", "Patient Type Name"]
# )

# age_patient_counts = pd.crosstab(
#     age_patient_data["AGE_GROUP"],
#     age_patient_data["Patient Type Name"]
# )

# age_patient_percentages = (
#     pd.crosstab(
#         age_patient_data["AGE_GROUP"],
#         age_patient_data["Patient Type Name"],
#         normalize="index"
#     ) * 100
# )

# st.subheader("Age Group Patient Type Count")

# st.dataframe(
#     age_patient_counts,
#     use_container_width=True
# )

# st.subheader("Age Group Patient Type Percentage (%)")

# st.dataframe(
#     age_patient_percentages.round(2),
#     use_container_width=True
# )

# fig_age_patient_distribution = px.bar(
#     age_patient_counts.reset_index(),
#     x="AGE_GROUP",
#     y=age_patient_counts.columns.tolist(),
#     barmode="group",
#     title="Hospitalized vs Outpatient by Age Group",
#     labels={
#         "AGE_GROUP": "Age Group",
#         "value": "Number of Patients",
#         "variable": "Patient Type"
#     }
# )

# st.plotly_chart(
#     fig_age_patient_distribution,
#     use_container_width=True
#     key="age_patient_distribution_chart_172"
# )

# st.success(
#     "Age group patient type distribution completed!"
# )




# Step 172: Patient Age Group vs Patient Type Distribution

st.divider()

st.header("Patient Age Group vs Patient Type Distribution")

age_patient_data = df.copy()

age_patient_data["Patient Type Name"] = (
    age_patient_data["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    })
)

age_patient_data = age_patient_data.dropna(
    subset=["AGE_GROUP", "Patient Type Name"]
)

age_patient_counts = pd.crosstab(
    age_patient_data["AGE_GROUP"],
    age_patient_data["Patient Type Name"]
)

age_patient_percentages = (
    pd.crosstab(
        age_patient_data["AGE_GROUP"],
        age_patient_data["Patient Type Name"],
        normalize="index"
    ) * 100
)

st.subheader("Age Group Patient Type Count")

st.dataframe(
    age_patient_counts,
    use_container_width=True
)

st.subheader("Age Group Patient Type Percentage (%)")

st.dataframe(
    age_patient_percentages.round(2),
    use_container_width=True
)

fig_age_patient_distribution = px.bar(
    age_patient_counts.reset_index(),
    x="AGE_GROUP",
    y=age_patient_counts.columns.tolist(),
    barmode="group",
    title="Hospitalized vs Outpatient by Age Group",
    labels={
        "AGE_GROUP": "Age Group",
        "value": "Number of Patients",
        "variable": "Patient Type"
    }
)

st.plotly_chart(
    fig_age_patient_distribution,
    use_container_width=True,
    key="age_patient_distribution_chart_172"
)

st.success(
    "Age group patient type distribution completed!"
)




# Step 173: Monthly Death Recorded Analysis

st.divider()

st.header("Monthly Death Recorded Analysis")

monthly_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

monthly_data["DEATH_DATE"] = pd.to_datetime(
    monthly_data["DATE_DIED"],
    errors="coerce"
)

monthly_data = monthly_data.dropna(
    subset=["DEATH_DATE"]
)

if not monthly_data.empty:

    monthly_data["Death Month"] = (
        monthly_data["DEATH_DATE"].dt.strftime("%B")
    )

    monthly_data["Month Number"] = (
        monthly_data["DEATH_DATE"].dt.month
    )

    monthly_summary = (
        monthly_data
        .groupby(["Month Number", "Death Month"])
        .size()
        .reset_index(name="Death Recorded")
        .sort_values("Month Number")
    )

    st.subheader("Monthly Death Records Table")

    st.dataframe(
        monthly_summary[
            ["Death Month", "Death Recorded"]
        ],
        use_container_width=True
    )

    fig_monthly_death = px.bar(
        monthly_summary,
        x="Death Month",
        y="Death Recorded",
        title="Monthly Death Recorded Distribution",
        text="Death Recorded"
    )

    fig_monthly_death.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_monthly_death,
        use_container_width=True
    ,
        key="monthly_death_chart_173"
    )

    st.success(
        "Monthly death analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available for monthly analysis."
    )

st.info(
    "This analysis uses recorded death dates in the dataset."
)


# Step 174: Quarterly Death Recorded Analysis

st.divider()

st.header("Quarterly Death Recorded Analysis")

quarterly_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

quarterly_data["DEATH_DATE"] = pd.to_datetime(
    quarterly_data["DATE_DIED"],
    errors="coerce"
)

quarterly_data = quarterly_data.dropna(
    subset=["DEATH_DATE"]
)

if not quarterly_data.empty:

    quarterly_data["Quarter"] = (
        quarterly_data["DEATH_DATE"]
        .dt.to_period("Q")
        .astype(str)
    )

    quarterly_summary = (
        quarterly_data
        .groupby("Quarter")
        .size()
        .reset_index(name="Death Recorded")
        .sort_values("Quarter")
    )

    st.subheader("Quarterly Death Records Table")

    st.dataframe(
        quarterly_summary,
        use_container_width=True
    )

    fig_quarterly_death = px.bar(
        quarterly_summary,
        x="Quarter",
        y="Death Recorded",
        title="Quarterly Death Recorded Distribution",
        text="Death Recorded"
    )

    fig_quarterly_death.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_quarterly_death,
        use_container_width=True
    ,
        key="quarterly_death_chart_174"
    )

    st.success(
        "Quarterly death analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available for quarterly analysis."
    )

st.info(
    "Each quarter represents three months. "
    "Only valid recorded death dates are included."
)



# Step 175: Yearly Death Recorded Analysis

st.divider()

st.header("Yearly Death Recorded Analysis")

yearly_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

yearly_data["DEATH_DATE"] = pd.to_datetime(
    yearly_data["DATE_DIED"],
    errors="coerce"
)

yearly_data = yearly_data.dropna(
    subset=["DEATH_DATE"]
)

if not yearly_data.empty:

    yearly_data["Death Year"] = (
        yearly_data["DEATH_DATE"].dt.year
    )

    yearly_summary = (
        yearly_data
        .groupby("Death Year")
        .size()
        .reset_index(name="Death Recorded")
        .sort_values("Death Year")
    )

    st.subheader("Yearly Death Records Table")

    st.dataframe(
        yearly_summary,
        use_container_width=True
    )

    fig_yearly_death = px.bar(
        yearly_summary,
        x="Death Year",
        y="Death Recorded",
        title="Yearly Death Recorded Distribution",
        text="Death Recorded"
    )

    fig_yearly_death.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_yearly_death,
        use_container_width=True
    ,
        key="yearly_death_chart_175"
    )

    st.success(
        "Yearly death analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available for yearly analysis."
    )

st.info(
    "This analysis counts only valid recorded death dates."
)



# # Step 176: Yearly Death Analysis by Gender

# st.divider()

# st.header("Yearly Death Analysis by Gender")

# yearly_gender_data = df[
#     df["DEATH_STATUS"] == "Death Recorded"
# ].copy()

# yearly_gender_data["DEATH_DATE"] = pd.to_datetime(
#     yearly_gender_data["DATE_DIED"],
#     errors="coerce"
# )

# yearly_gender_data = yearly_gender_data.dropna(
#     subset=["DEATH_DATE", "GENDER"]
# )

# if not yearly_gender_data.empty:

#     yearly_gender_data["Death Year"] = (
#         yearly_gender_data["DEATH_DATE"].dt.year
#     )

#     yearly_gender_summary = pd.crosstab(
#         yearly_gender_data["Death Year"],
#         yearly_gender_data["GENDER"]
#     ).reset_index()

#     st.subheader("Yearly Death by Gender Table")

#     st.dataframe(
#         yearly_gender_summary,
#         use_container_width=True
#     )

#     fig_yearly_gender = px.bar(
#         yearly_gender_summary,
#         x="Death Year",
#         y=[
#             column for column in yearly_gender_summary.columns
#             if column != "Death Year"
#         ],
#         barmode="group",
#         title="Yearly Death Records by Gender",
#         labels={
#             "value": "Death Records",
#             "variable": "Gender"
#         }
#     )

#     st.plotly_chart(
#         fig_yearly_gender,
#         use_container_width=True
#     ,
#         key="yearly_gender_death_chart_176"
#     )

#     st.success(
#         "Yearly death analysis by gender completed!"
#     )

# else:
#     st.warning(
#         "No valid death date or gender data available."
#     )

# st.info(
#     "This chart compares recorded death counts by year and gender. "
#     "It does not show population-based death rates."
# )




# Step 176: Yearly Death Analysis by Gender

st.divider()

st.header("Yearly Death Analysis by Gender")

yearly_gender_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

# Convert SEX values into Gender names
yearly_gender_data["Gender"] = (
    yearly_gender_data["SEX"].map({
        1: "Female",
        2: "Male"
    })
)

# Convert Death Date into Datetime
yearly_gender_data["DEATH_DATE"] = pd.to_datetime(
    yearly_gender_data["DATE_DIED"],
    errors="coerce"
)

# Remove missing values
yearly_gender_data = yearly_gender_data.dropna(
    subset=["DEATH_DATE", "Gender"]
)

if not yearly_gender_data.empty:

    # Extract Death Year
    yearly_gender_data["Death Year"] = (
        yearly_gender_data["DEATH_DATE"].dt.year
    )

    # Calculate Yearly Death by Gender
    yearly_gender_summary = pd.crosstab(
        yearly_gender_data["Death Year"],
        yearly_gender_data["Gender"]
    ).reindex(
        columns=["Female", "Male"],
        fill_value=0
    ).reset_index()

    st.subheader("Yearly Death by Gender Table")

    st.dataframe(
        yearly_gender_summary,
        use_container_width=True
    )

    # Create Bar Chart
    fig_yearly_gender = px.bar(
        yearly_gender_summary,
        x="Death Year",
        y=["Female", "Male"],
        barmode="group",
        title="Yearly Death Records by Gender",
        labels={
            "value": "Death Records",
            "variable": "Gender"
        }
    )

    st.plotly_chart(
        fig_yearly_gender,
        use_container_width=True,
        key="yearly_gender_death_chart_176"
    )

    st.success(
        "Yearly death analysis by gender completed!"
    )

else:
    st.warning(
        "No valid death date or gender data available."
    )

st.info(
    "This chart compares recorded death counts by year and gender. "
    "It does not show population-based death rates."
)




# Step 177: Yearly Death Analysis by Patient Type

st.divider()

st.header("Yearly Death Analysis by Patient Type")

yearly_patient_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

yearly_patient_data["DEATH_DATE"] = pd.to_datetime(
    yearly_patient_data["DATE_DIED"],
    errors="coerce"
)

yearly_patient_data["Patient Type Name"] = (
    yearly_patient_data["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    })
)

yearly_patient_data = yearly_patient_data.dropna(
    subset=["DEATH_DATE", "Patient Type Name"]
)

if not yearly_patient_data.empty:

    yearly_patient_data["Death Year"] = (
        yearly_patient_data["DEATH_DATE"].dt.year
    )

    yearly_patient_summary = pd.crosstab(
        yearly_patient_data["Death Year"],
        yearly_patient_data["Patient Type Name"]
    ).reset_index()

    st.subheader("Yearly Death by Patient Type Table")

    st.dataframe(
        yearly_patient_summary,
        use_container_width=True
    )

    fig_yearly_patient = px.bar(
        yearly_patient_summary,
        x="Death Year",
        y=[
            column for column in yearly_patient_summary.columns
            if column != "Death Year"
        ],
        barmode="group",
        title="Yearly Death Records by Patient Type",
        labels={
            "value": "Death Records",
            "variable": "Patient Type"
        }
    )

    st.plotly_chart(
        fig_yearly_patient,
        use_container_width=True
    ,
        key="yearly_patient_type_death_chart_177"
    )

    st.success(
        "Yearly death analysis by patient type completed!"
    )

else:
    st.warning(
        "No valid death date or patient type data available."
    )

st.info(
    "This chart compares recorded death counts. "
    "It does not establish that patient type caused death."
)



# Step 178: Yearly Death Analysis by Age Group

st.divider()

st.header("Yearly Death Analysis by Age Group")

yearly_age_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

yearly_age_data["DEATH_DATE"] = pd.to_datetime(
    yearly_age_data["DATE_DIED"],
    errors="coerce"
)

yearly_age_data = yearly_age_data.dropna(
    subset=["DEATH_DATE", "AGE_GROUP"]
)

if not yearly_age_data.empty:

    yearly_age_data["Death Year"] = (
        yearly_age_data["DEATH_DATE"].dt.year
    )

    yearly_age_summary = pd.crosstab(
        yearly_age_data["Death Year"],
        yearly_age_data["AGE_GROUP"]
    ).reset_index()

    st.subheader("Yearly Death by Age Group Table")

    st.dataframe(
        yearly_age_summary,
        use_container_width=True
    )

    age_columns = [
        column for column in yearly_age_summary.columns
        if column != "Death Year"
    ]

    fig_yearly_age = px.bar(
        yearly_age_summary,
        x="Death Year",
        y=age_columns,
        barmode="group",
        title="Yearly Death Records by Age Group",
        labels={
            "value": "Death Records",
            "variable": "Age Group"
        }
    )

    st.plotly_chart(
        fig_yearly_age,
        use_container_width=True
    ,
        key="yearly_age_group_death_chart_178"
    )

    st.success(
        "Yearly death analysis by age group completed!"
    )

else:
    st.warning(
        "No valid death date or age group data available."
    )

st.info(
    "This chart compares recorded death counts by age group "
    "and year. It does not show population-based death rates."
)


# # Step 179: Monthly Death Analysis by Gender

# st.divider()

# st.header("Monthly Death Analysis by Gender")

# monthly_gender_data = df[
#     df["DEATH_STATUS"] == "Death Recorded"
# ].copy()

# monthly_gender_data["DEATH_DATE"] = pd.to_datetime(
#     monthly_gender_data["DATE_DIED"],
#     errors="coerce"
# )

# monthly_gender_data = monthly_gender_data.dropna(
#     subset=["DEATH_DATE", "GENDER"]
# )

# if not monthly_gender_data.empty:

#     monthly_gender_data["Month Number"] = (
#         monthly_gender_data["DEATH_DATE"].dt.month
#     )

#     monthly_gender_data["Death Month"] = (
#         monthly_gender_data["DEATH_DATE"].dt.strftime("%B")
#     )

#     monthly_gender_summary = (
#         pd.crosstab(
#             [
#                 monthly_gender_data["Month Number"],
#                 monthly_gender_data["Death Month"]
#             ],
#             monthly_gender_data["GENDER"]
#         )
#         .reset_index()
#         .sort_values("Month Number")
#     )

#     st.subheader("Monthly Death by Gender Table")

#     st.dataframe(
#         monthly_gender_summary.drop(
#             columns=["Month Number"]
#         ),
#         use_container_width=True
#     )

#     gender_columns = [
#         column for column in monthly_gender_summary.columns
#         if column not in ["Month Number", "Death Month"]
#     ]

#     fig_monthly_gender = px.bar(
#         monthly_gender_summary,
#         x="Death Month",
#         y=gender_columns,
#         barmode="group",
#         title="Monthly Death Records by Gender",
#         labels={
#             "value": "Death Records",
#             "variable": "Gender"
#         }
#     )

#     st.plotly_chart(
#         fig_monthly_gender,
#         use_container_width=True
#     ,
#         key="monthly_gender_death_chart_179"
#     )

#     st.success(
#         "Monthly death analysis by gender completed!"
#     )

# else:
#     st.warning(
#         "No valid death date or gender data available."
#     )

# st.info(
#     "This chart compares recorded death counts by month "
#     "and gender, not population-based death rates."
# )




# Step 179: Monthly Death Analysis by Gender

st.divider()

st.header("Monthly Death Analysis by Gender")

monthly_gender_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

# Convert SEX values into Gender names
monthly_gender_data["Gender"] = (
    monthly_gender_data["SEX"].map({
        1: "Female",
        2: "Male"
    })
)

# Convert Death Date into Datetime
monthly_gender_data["DEATH_DATE"] = pd.to_datetime(
    monthly_gender_data["DATE_DIED"],
    errors="coerce"
)

# Remove missing values
monthly_gender_data = monthly_gender_data.dropna(
    subset=["DEATH_DATE", "Gender"]
)

if not monthly_gender_data.empty:

    # Extract Month Number and Month Name
    monthly_gender_data["Month Number"] = (
        monthly_gender_data["DEATH_DATE"].dt.month
    )

    monthly_gender_data["Death Month"] = (
        monthly_gender_data["DEATH_DATE"].dt.strftime("%B")
    )

    # Calculate Monthly Death by Gender
    monthly_gender_summary = (
        pd.crosstab(
            [
                monthly_gender_data["Month Number"],
                monthly_gender_data["Death Month"]
            ],
            monthly_gender_data["Gender"]
        )
        .reindex(columns=["Female", "Male"], fill_value=0)
        .reset_index()
        .sort_values("Month Number")
    )

    st.subheader("Monthly Death by Gender Table")

    st.dataframe(
        monthly_gender_summary.drop(
            columns=["Month Number"]
        ),
        use_container_width=True
    )

    # Create Bar Chart
    fig_monthly_gender = px.bar(
        monthly_gender_summary,
        x="Death Month",
        y=["Female", "Male"],
        barmode="group",
        title="Monthly Death Records by Gender",
        labels={
            "value": "Death Records",
            "variable": "Gender"
        }
    )

    st.plotly_chart(
        fig_monthly_gender,
        use_container_width=True,
        key="monthly_gender_death_chart_179"
    )

    st.success(
        "Monthly death analysis by gender completed!"
    )

else:
    st.warning(
        "No valid death date or gender data available."
    )

st.info(
    "This chart compares recorded death counts by month "
    "and gender, not population-based death rates."
)






# Step 180: Monthly Death Analysis by Patient Type

st.divider()

st.header("Monthly Death Analysis by Patient Type")

monthly_patient_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

monthly_patient_data["DEATH_DATE"] = pd.to_datetime(
    monthly_patient_data["DATE_DIED"],
    errors="coerce"
)

monthly_patient_data["Patient Type Name"] = (
    monthly_patient_data["PATIENT_TYPE"].map({
        1: "Outpatient",
        2: "Hospitalized"
    })
)

monthly_patient_data = monthly_patient_data.dropna(
    subset=["DEATH_DATE", "Patient Type Name"]
)

if not monthly_patient_data.empty:

    monthly_patient_data["Month Number"] = (
        monthly_patient_data["DEATH_DATE"].dt.month
    )

    monthly_patient_data["Death Month"] = (
        monthly_patient_data["DEATH_DATE"].dt.strftime("%B")
    )

    monthly_patient_summary = (
        pd.crosstab(
            [
                monthly_patient_data["Month Number"],
                monthly_patient_data["Death Month"]
            ],
            monthly_patient_data["Patient Type Name"]
        )
        .reset_index()
        .sort_values("Month Number")
    )

    st.subheader("Monthly Death by Patient Type Table")

    st.dataframe(
        monthly_patient_summary.drop(
            columns=["Month Number"]
        ),
        use_container_width=True
    )

    patient_type_columns = [
        column for column in monthly_patient_summary.columns
        if column not in ["Month Number", "Death Month"]
    ]

    fig_monthly_patient = px.bar(
        monthly_patient_summary,
        x="Death Month",
        y=patient_type_columns,
        barmode="group",
        title="Monthly Death Records by Patient Type",
        labels={
            "value": "Death Records",
            "variable": "Patient Type"
        }
    )

    st.plotly_chart(
        fig_monthly_patient,
        use_container_width=True
    ,
        key="monthly_patient_type_death_chart_180"
    )

    st.success(
        "Monthly death analysis by patient type completed!"
    )

else:
    st.warning(
        "No valid death date or patient type data available."
    )

st.info(
    "This chart compares recorded death counts by month "
    "and patient type. It does not establish causation."
)




# Step 181: Monthly Death Analysis by Age Group

st.divider()

st.header("Monthly Death Analysis by Age Group")

monthly_age_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

monthly_age_data["DEATH_DATE"] = pd.to_datetime(
    monthly_age_data["DATE_DIED"],
    errors="coerce"
)

monthly_age_data = monthly_age_data.dropna(
    subset=["DEATH_DATE", "AGE_GROUP"]
)

if not monthly_age_data.empty:

    monthly_age_data["Month Number"] = (
        monthly_age_data["DEATH_DATE"].dt.month
    )

    monthly_age_data["Death Month"] = (
        monthly_age_data["DEATH_DATE"].dt.strftime("%B")
    )

    monthly_age_summary = (
        pd.crosstab(
            [
                monthly_age_data["Month Number"],
                monthly_age_data["Death Month"]
            ],
            monthly_age_data["AGE_GROUP"]
        )
        .reset_index()
        .sort_values("Month Number")
    )

    st.subheader("Monthly Death by Age Group Table")

    st.dataframe(
        monthly_age_summary.drop(
            columns=["Month Number"]
        ),
        use_container_width=True
    )

    age_columns = [
        column for column in monthly_age_summary.columns
        if column not in ["Month Number", "Death Month"]
    ]

    fig_monthly_age = px.bar(
        monthly_age_summary,
        x="Death Month",
        y=age_columns,
        barmode="group",
        title="Monthly Death Records by Age Group",
        labels={
            "value": "Death Records",
            "variable": "Age Group"
        }
    )

    st.plotly_chart(
        fig_monthly_age,
        use_container_width=True
    ,
        key="monthly_age_group_death_chart_181"
    )

    st.success(
        "Monthly death analysis by age group completed!"
    )

else:
    st.warning(
        "No valid death date or age group data available."
    )

st.info(
    "This chart compares recorded death counts by month "
    "and age group. It does not show population-based death rates."
)



# Step 182: Monthly Death Trend Analysis

st.divider()

st.header("Monthly Death Trend Analysis")

monthly_trend_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

monthly_trend_data["DEATH_DATE"] = pd.to_datetime(
    monthly_trend_data["DATE_DIED"],
    errors="coerce"
)

monthly_trend_data = monthly_trend_data.dropna(
    subset=["DEATH_DATE"]
)

if not monthly_trend_data.empty:

    monthly_trend_data["Year-Month"] = (
        monthly_trend_data["DEATH_DATE"].dt.to_period("M")
    )

    monthly_trend_summary = (
        monthly_trend_data
        .groupby("Year-Month")
        .size()
        .reset_index(name="Death Recorded")
    )

    monthly_trend_summary["Year-Month"] = (
        monthly_trend_summary["Year-Month"].astype(str)
    )

    st.subheader("Monthly Death Trend Table")

    st.dataframe(
        monthly_trend_summary,
        use_container_width=True
    )

    fig_monthly_trend = px.line(
        monthly_trend_summary,
        x="Year-Month",
        y="Death Recorded",
        markers=True,
        title="Monthly Death Trend by Year",
        labels={
            "Year-Month": "Year and Month",
            "Death Recorded": "Number of Deaths"
        }
    )

    st.plotly_chart(
        fig_monthly_trend,
        use_container_width=True
    ,
        key="monthly_death_trend_chart_182"
    )

    st.success(
        "Monthly death trend analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available for trend analysis."
    )

st.info(
    "This chart shows the number of death records "
    "for each calendar month and year."
)


# Step 183: Weekly Death Trend Analysis

st.divider()

st.header("Weekly Death Trend Analysis")

weekly_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

weekly_data["DEATH_DATE"] = pd.to_datetime(
    weekly_data["DATE_DIED"],
    errors="coerce"
)

weekly_data = weekly_data.dropna(
    subset=["DEATH_DATE"]
)

if not weekly_data.empty:

    weekly_data["Week"] = (
        weekly_data["DEATH_DATE"]
        .dt.to_period("W")
        .astype(str)
    )

    weekly_summary = (
        weekly_data
        .groupby("Week")
        .size()
        .reset_index(name="Death Recorded")
        .sort_values("Week")
    )

    st.subheader("Weekly Death Records Table")

    st.dataframe(
        weekly_summary,
        use_container_width=True
    )

    fig_weekly_trend = px.line(
        weekly_summary,
        x="Week",
        y="Death Recorded",
        markers=True,
        title="Weekly Death Recorded Trend",
        labels={
            "Week": "Week",
            "Death Recorded": "Number of Deaths"
        }
    )

    st.plotly_chart(
        fig_weekly_trend,
        use_container_width=True
    ,
        key="weekly_death_trend_chart_183"
    )

    st.success(
        "Weekly death trend analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available for weekly analysis."
    )

st.info(
    "This chart displays recorded death counts for each week."
)



# Step 184: Monthly Patient Records Analysis

st.divider()

st.header("Monthly Patient Records Analysis")

monthly_patient_records = df.copy()

monthly_patient_records["DEATH_DATE"] = pd.to_datetime(
    monthly_patient_records["DATE_DIED"],
    errors="coerce"
)

monthly_patient_records["RECORD_DATE"] = pd.to_datetime(
    monthly_patient_records["DATE_DIED"],
    errors="coerce"
)

monthly_patient_records = monthly_patient_records.dropna(
    subset=["RECORD_DATE"]
)

if not monthly_patient_records.empty:

    monthly_patient_records["Year-Month"] = (
        monthly_patient_records["RECORD_DATE"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_records_summary = (
        monthly_patient_records
        .groupby("Year-Month")
        .agg(
            Total_Records=("DEATH_STATUS", "size"),
            Death_Recorded=(
                "DEATH_STATUS",
                lambda values: (values == "Death Recorded").sum()
            )
        )
        .reset_index()
    )

    st.subheader("Monthly Patient Records Table")

    st.dataframe(
        monthly_records_summary,
        use_container_width=True
    )

    fig_monthly_records = px.bar(
        monthly_records_summary,
        x="Year-Month",
        y=["Total_Records", "Death_Recorded"],
        barmode="group",
        title="Monthly Patient Records and Death Records",
        labels={
            "value": "Number of Records",
            "variable": "Record Type"
        }
    )

    st.plotly_chart(
        fig_monthly_records,
        use_container_width=True
    ,
        key="monthly_patient_records_chart_184"
    )

    st.success(
        "Monthly patient records analysis completed!"
    )

else:
    st.warning(
        "No valid dates available for this analysis."
    )

st.info(
    "This analysis groups records by DATE_DIED. "
    "It does not represent all patients' admission months."
)




# Step 185: Monthly Death Percentage Distribution

st.divider()

st.header("Monthly Death Percentage Distribution")

monthly_percentage_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

monthly_percentage_data["DEATH_DATE"] = pd.to_datetime(
    monthly_percentage_data["DATE_DIED"],
    errors="coerce"
)

monthly_percentage_data = monthly_percentage_data.dropna(
    subset=["DEATH_DATE"]
)

if not monthly_percentage_data.empty:

    monthly_percentage_data["Year-Month"] = (
        monthly_percentage_data["DEATH_DATE"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_percentage_summary = (
        monthly_percentage_data
        .groupby("Year-Month")
        .size()
        .reset_index(name="Death Recorded")
    )

    total_deaths = monthly_percentage_summary[
        "Death Recorded"
    ].sum()

    monthly_percentage_summary["Percentage (%)"] = (
        monthly_percentage_summary["Death Recorded"]
        / total_deaths * 100
    ).round(2)

    st.subheader("Monthly Death Percentage Table")

    st.dataframe(
        monthly_percentage_summary,
        use_container_width=True
    )

    fig_monthly_percentage = px.bar(
        monthly_percentage_summary,
        x="Year-Month",
        y="Percentage (%)",
        title="Monthly Share of Total Recorded Deaths",
        text="Percentage (%)"
    )

    fig_monthly_percentage.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig_monthly_percentage,
        use_container_width=True
    ,
        key="monthly_death_percentage_chart_185"
    )

    st.success(
        "Monthly death percentage analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available for this analysis."
    )

st.info(
    "Percentages show each month's share of all recorded deaths. "
    "They are not monthly population-based death rates."
)



# Step 186: Death Analysis by Day of the Week

st.divider()

st.header("Death Analysis by Day of the Week")

weekday_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

weekday_data["DEATH_DATE"] = pd.to_datetime(
    weekday_data["DATE_DIED"],
    errors="coerce"
)

weekday_data = weekday_data.dropna(
    subset=["DEATH_DATE"]
)

if not weekday_data.empty:

    weekday_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]

    weekday_data["Day Name"] = (
        weekday_data["DEATH_DATE"].dt.day_name()
    )

    weekday_summary = (
        weekday_data["Day Name"]
        .value_counts()
        .reindex(weekday_order, fill_value=0)
        .reset_index()
    )

    weekday_summary.columns = [
        "Day of Week",
        "Death Recorded"
    ]

    st.subheader("Weekday Death Records Table")

    st.dataframe(
        weekday_summary,
        use_container_width=True
    )

    fig_weekday = px.bar(
        weekday_summary,
        x="Day of Week",
        y="Death Recorded",
        title="Death Records by Day of the Week",
        text="Death Recorded"
    )

    fig_weekday.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_weekday,
        use_container_width=True
    ,
        key="weekday_death_chart_186"
    )

    st.success(
        "Weekday death analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available."
    )

st.info(
    "This analysis shows recorded death counts by weekday. "
    "It does not indicate that a particular weekday caused deaths."
)




# Step 187: Death Analysis by Month of the Year

st.divider()

st.header("Death Analysis by Month of the Year")

month_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

month_data["DEATH_DATE"] = pd.to_datetime(
    month_data["DATE_DIED"],
    errors="coerce"
)

month_data = month_data.dropna(
    subset=["DEATH_DATE"]
)

if not month_data.empty:

    month_order = [
        "January", "February", "March",
        "April", "May", "June",
        "July", "August", "September",
        "October", "November", "December"
    ]

    month_data["Month Name"] = (
        month_data["DEATH_DATE"].dt.month_name()
    )

    month_summary = (
        month_data["Month Name"]
        .value_counts()
        .reindex(month_order, fill_value=0)
        .reset_index()
    )

    month_summary.columns = [
        "Month",
        "Death Recorded"
    ]

    st.subheader("Monthly Death Records Table")

    st.dataframe(
        month_summary,
        use_container_width=True
    )

    fig_month_analysis = px.bar(
        month_summary,
        x="Month",
        y="Death Recorded",
        title="Death Records by Month of the Year",
        text="Death Recorded"
    )

    fig_month_analysis.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_month_analysis,
        use_container_width=True
    ,
        key="month_of_year_death_chart_187"
    )

    st.success(
        "Month of the year death analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available."
    )

st.info(
    "This chart compares recorded death counts for each month "
    "across all years in the dataset."
)



# Step 188: Death Analysis by Year and Quarter

st.divider()

st.header("Death Analysis by Year and Quarter")

quarter_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

quarter_data["DEATH_DATE"] = pd.to_datetime(
    quarter_data["DATE_DIED"],
    errors="coerce"
)

quarter_data = quarter_data.dropna(
    subset=["DEATH_DATE"]
)

if not quarter_data.empty:

    quarter_data["Year"] = (
        quarter_data["DEATH_DATE"].dt.year
    )

    quarter_data["Quarter"] = (
        quarter_data["DEATH_DATE"]
        .dt.to_period("Q")
        .astype(str)
    )

    quarter_summary = (
        quarter_data
        .groupby(["Year", "Quarter"])
        .size()
        .reset_index(name="Death Recorded")
    )

    st.subheader("Yearly Quarterly Death Table")

    st.dataframe(
        quarter_summary,
        use_container_width=True
    )

    fig_quarter_analysis = px.bar(
        quarter_summary,
        x="Quarter",
        y="Death Recorded",
        color="Year",
        barmode="group",
        title="Death Records by Year and Quarter",
        text="Death Recorded"
    )

    st.plotly_chart(
        fig_quarter_analysis,
        use_container_width=True
    ,
        key="year_quarter_death_chart_188"
    )

    st.success(
        "Year and quarter death analysis completed!"
    )

else:
    st.warning(
        "No valid death dates available."
    )

st.info(
    "Q1 = January–March, Q2 = April–June, "
    "Q3 = July–September, Q4 = October–December."
)



# Step 189: Download Monthly Death Analysis Report

st.divider()

st.header("Download Monthly Death Analysis Report")

report_189 = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

report_189["DEATH_DATE"] = pd.to_datetime(
    report_189["DATE_DIED"],
    errors="coerce"
)

report_189 = report_189.dropna(
    subset=["DEATH_DATE"]
)

if not report_189.empty:

    report_189["Year-Month"] = (
        report_189["DEATH_DATE"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_report_189 = (
        report_189
        .groupby("Year-Month")
        .size()
        .reset_index(name="Death Recorded")
    )

    total_deaths_189 = monthly_report_189[
        "Death Recorded"
    ].sum()

    monthly_report_189["Percentage (%)"] = (
        monthly_report_189["Death Recorded"]
        / total_deaths_189 * 100
    ).round(2)

    st.subheader("Monthly Death Report")

    st.dataframe(
        monthly_report_189,
        use_container_width=True
    )

    csv_report_189 = (
        monthly_report_189
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="Download Monthly Death Report CSV",
        data=csv_report_189,
        file_name="Monthly_Death_Analysis_Report.csv",
        mime="text/csv",
        key="monthly_death_report_download_189"
    )

    st.success(
        "Monthly death report generated successfully!"
    )

else:
    st.warning(
        "No valid death records available for the report."
    )
    
    
    
# Step 190: Download Yearly Death Analysis Report

st.divider()

st.header("Download Yearly Death Analysis Report")

yearly_report_data = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

yearly_report_data["DEATH_DATE"] = pd.to_datetime(
    yearly_report_data["DATE_DIED"],
    errors="coerce"
)

yearly_report_data = yearly_report_data.dropna(
    subset=["DEATH_DATE"]
)

if not yearly_report_data.empty:

    yearly_report_data["Year"] = (
        yearly_report_data["DEATH_DATE"].dt.year
    )

    yearly_summary = (
        yearly_report_data
        .groupby("Year")
        .size()
        .reset_index(name="Death Recorded")
    )

    total_yearly_deaths = yearly_summary[
        "Death Recorded"
    ].sum()

    yearly_summary["Percentage (%)"] = (
        yearly_summary["Death Recorded"]
        / total_yearly_deaths * 100
    ).round(2)

    st.subheader("Yearly Death Report")

    st.dataframe(
        yearly_summary,
        use_container_width=True
    )

    yearly_csv = (
        yearly_summary
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="Download Yearly Death Report CSV",
        data=yearly_csv,
        file_name="Yearly_Death_Analysis_Report.csv",
        mime="text/csv",
        key="yearly_death_report_download_190"
    )

    st.success(
        "Yearly death report generated successfully!"
    )

else:
    st.warning(
        "No valid death records available."
    )

st.info(
    "Percentages show each year's share of all recorded deaths "
    "in the dataset, not a population-based death rate."
)



# # Step 191: Download Patient Death Records

# st.divider()

# st.header("Download Patient Death Records")

# death_records_191 = df[
#     df["DEATH_STATUS"] == "Death Recorded"
# ].copy()

# if not death_records_191.empty:

#     death_records_191["DEATH_DATE"] = pd.to_datetime(
#         death_records_191["DATE_DIED"],
#         errors="coerce"
#     )

#     death_records_191 = death_records_191.dropna(
#         subset=["DEATH_DATE"]
#     )

#     selected_columns = [
#         "AGE",
#         "GENDER",
#         "PATIENT_TYPE",
#         "DEATH_DATE",
#         "AGE_GROUP"
#     ]

#     death_records_report = death_records_191[
#         selected_columns
#     ].copy()

#     death_records_report["PATIENT_TYPE"] = (
#         death_records_report["PATIENT_TYPE"].map({
#             1: "Outpatient",
#             2: "Hospitalized"
#         })
#     )

#     st.subheader("Patient Death Records Table")

#     st.dataframe(
#         death_records_report,
#         use_container_width=True
#     )

#     death_records_csv = (
#         death_records_report
#         .to_csv(index=False)
#         .encode("utf-8")
#     )

#     st.download_button(
#         label="Download Patient Death Records CSV",
#         data=death_records_csv,
#         file_name="Patient_Death_Records.csv",
#         mime="text/csv",
#         key="patient_death_records_download_191"
#     )

#     st.metric(
#         "Total Death Records",
#         f"{len(death_records_report):,}"
#     )

#     st.success(
#         "Patient death records report generated successfully!"
#     )

# else:
#     st.warning("No death records available.")

# st.info(
#     "This report contains patient information from the dataset "
#     "for educational analysis. Handle patient data responsibly."
# )




# Step 191: Download Patient Death Records

st.divider()

st.header("Download Patient Death Records")

death_records_191 = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

if not death_records_191.empty:

    # Convert SEX values into Gender names
    death_records_191["Gender"] = (
        death_records_191["SEX"].map({
            1: "Female",
            2: "Male"
        })
    )

    # Convert Death Date into Datetime
    death_records_191["DEATH_DATE"] = pd.to_datetime(
        death_records_191["DATE_DIED"],
        errors="coerce"
    )

    # Remove Missing Death Dates
    death_records_191 = death_records_191.dropna(
        subset=["DEATH_DATE"]
    )

    # Select Required Columns
    selected_columns = [
        "AGE",
        "Gender",
        "PATIENT_TYPE",
        "DEATH_DATE",
        "AGE_GROUP"
    ]

    death_records_report = death_records_191[
        selected_columns
    ].copy()

    # Convert Patient Type into Names
    death_records_report["PATIENT_TYPE"] = (
        death_records_report["PATIENT_TYPE"].map({
            1: "Outpatient",
            2: "Hospitalized"
        })
    )

    st.subheader("Patient Death Records Table")

    st.dataframe(
        death_records_report,
        use_container_width=True
    )

    # Convert Report into CSV
    death_records_csv = (
        death_records_report
        .to_csv(index=False)
        .encode("utf-8")
    )

    # Download Button
    st.download_button(
        label="Download Patient Death Records CSV",
        data=death_records_csv,
        file_name="Patient_Death_Records.csv",
        mime="text/csv",
        key="patient_death_records_download_191"
    )

    # Total Death Records
    st.metric(
        "Total Death Records",
        f"{len(death_records_report):,}"
    )

    st.success(
        "Patient death records report generated successfully!"
    )

else:
    st.warning("No death records available.")

st.info(
    "This report contains patient information from the dataset "
    "for educational analysis. Handle patient data responsibly."
)






# # Step 192: Patient Death Records by Gender Report

# st.divider()

# st.header("Patient Death Records by Gender Report")

# gender_death_192 = df[
#     df["DEATH_STATUS"] == "Death Recorded"
# ].copy()

# if not gender_death_192.empty:

#     gender_summary_192 = (
#         gender_death_192
#         .groupby("GENDER")
#         .size()
#         .reset_index(name="Death Recorded")
#     )

#     total_deaths_192 = gender_summary_192[
#         "Death Recorded"
#     ].sum()

#     gender_summary_192["Percentage (%)"] = (
#         gender_summary_192["Death Recorded"]
#         / total_deaths_192 * 100
#     ).round(2)

#     st.subheader("Gender-wise Death Summary")

#     st.dataframe(
#         gender_summary_192,
#         use_container_width=True
#     )

#     fig_gender_192 = px.bar(
#         gender_summary_192,
#         x="GENDER",
#         y="Death Recorded",
#         color="GENDER",
#         text="Death Recorded",
#         title="Recorded Deaths by Gender"
#     )

#     st.plotly_chart(
#         fig_gender_192,
#         use_container_width=True
#     ,
#         key="gender_death_report_chart_192"
#     )

#     gender_csv_192 = (
#         gender_summary_192
#         .to_csv(index=False)
#         .encode("utf-8")
#     )

#     st.download_button(
#         label="Download Gender Death Report CSV",
#         data=gender_csv_192,
#         file_name="Gender_Death_Report.csv",
#         mime="text/csv",
#         key="gender_death_report_download_192"
#     )

#     st.success(
#         "Gender-wise death report generated successfully!"
#     )

# else:
#     st.warning("No death records available.")

# st.info(
#     "This report compares recorded death counts by gender. "
#     "It does not establish that gender caused these outcomes."
# )




# Step 192: Patient Death Records by Gender Report

st.divider()

st.header("Patient Death Records by Gender Report")

gender_death_192 = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

if not gender_death_192.empty:

    # Convert SEX values into Gender names
    gender_death_192["Gender"] = (
        gender_death_192["SEX"].map({
            1: "Female",
            2: "Male"
        })
    )

    # Remove Missing Gender Values
    gender_death_192 = gender_death_192.dropna(
        subset=["Gender"]
    )

    if not gender_death_192.empty:

        # Calculate Gender-wise Death Summary
        gender_summary_192 = (
            gender_death_192
            .groupby("Gender")
            .size()
            .reset_index(name="Death Recorded")
        )

        total_deaths_192 = gender_summary_192[
            "Death Recorded"
        ].sum()

        gender_summary_192["Percentage (%)"] = (
            gender_summary_192["Death Recorded"]
            / total_deaths_192 * 100
        ).round(2)

        st.subheader("Gender-wise Death Summary")

        st.dataframe(
            gender_summary_192,
            use_container_width=True
        )

        # Create Bar Chart
        fig_gender_192 = px.bar(
            gender_summary_192,
            x="Gender",
            y="Death Recorded",
            color="Gender",
            text="Death Recorded",
            title="Recorded Deaths by Gender"
        )

        st.plotly_chart(
            fig_gender_192,
            use_container_width=True,
            key="gender_death_report_chart_192"
        )

        # Convert Report into CSV
        gender_csv_192 = (
            gender_summary_192
            .to_csv(index=False)
            .encode("utf-8")
        )

        # Download Button
        st.download_button(
            label="Download Gender Death Report CSV",
            data=gender_csv_192,
            file_name="Gender_Death_Report.csv",
            mime="text/csv",
            key="gender_death_report_download_192"
        )

        st.success(
            "Gender-wise death report generated successfully!"
        )

    else:
        st.warning("No valid gender records available.")

else:
    st.warning("No death records available.")

st.info(
    "This report compares recorded death counts by gender. "
    "It does not establish that gender caused these outcomes."
)




# Step 193: Patient Death Records by Age Group Report

st.divider()

st.header("Patient Death Records by Age Group Report")

age_death_193 = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

if not age_death_193.empty:

    age_order_193 = [
        "0-18",
        "19-30",
        "31-45",
        "46-60",
        "60+"
    ]

    age_summary_193 = (
        age_death_193["AGE_GROUP"]
        .value_counts()
        .reindex(age_order_193, fill_value=0)
        .reset_index()
    )

    age_summary_193.columns = [
        "Age Group",
        "Death Recorded"
    ]

    total_deaths_193 = age_summary_193[
        "Death Recorded"
    ].sum()

    age_summary_193["Percentage (%)"] = (
        age_summary_193["Death Recorded"]
        / total_deaths_193 * 100
    ).round(2)

    st.subheader("Age Group Death Summary")

    st.dataframe(
        age_summary_193,
        use_container_width=True
    )

    fig_age_193 = px.bar(
        age_summary_193,
        x="Age Group",
        y="Death Recorded",
        text="Death Recorded",
        title="Recorded Deaths by Age Group"
    )

    st.plotly_chart(
        fig_age_193,
        use_container_width=True
    ,
        key="age_group_death_report_chart_193"
    )

    age_csv_193 = (
        age_summary_193
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="Download Age Group Death Report CSV",
        data=age_csv_193,
        file_name="Age_Group_Death_Report.csv",
        mime="text/csv",
        key="age_group_death_report_download_193"
    )

    st.success(
        "Age group death report generated successfully!"
    )

else:
    st.warning("No death records available.")

st.info(
    "Percentages represent each age group's share of all "
    "recorded deaths, not the age group's population-based death rate."
)



# Step 194: Patient Death Records by Patient Type Report

st.divider()

st.header("Patient Death Records by Patient Type Report")

patient_death_194 = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

if not patient_death_194.empty:

    patient_death_194["Patient Type"] = (
        patient_death_194["PATIENT_TYPE"].map({
            1: "Outpatient",
            2: "Hospitalized"
        })
    )

    patient_summary_194 = (
        patient_death_194
        .groupby("Patient Type")
        .size()
        .reindex(
            ["Outpatient", "Hospitalized"],
            fill_value=0
        )
        .reset_index(name="Death Recorded")
    )

    total_deaths_194 = patient_summary_194[
        "Death Recorded"
    ].sum()

    patient_summary_194["Percentage (%)"] = (
        patient_summary_194["Death Recorded"]
        / total_deaths_194 * 100
    ).round(2)

    st.subheader("Patient Type Death Summary")

    st.dataframe(
        patient_summary_194,
        use_container_width=True
    )

    fig_patient_194 = px.bar(
        patient_summary_194,
        x="Patient Type",
        y="Death Recorded",
        text="Death Recorded",
        color="Patient Type",
        title="Recorded Deaths by Patient Type"
    )

    st.plotly_chart(
        fig_patient_194,
        use_container_width=True
    ,
        key="patient_type_death_report_chart_194"
    )

    patient_csv_194 = (
        patient_summary_194
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="Download Patient Type Death Report CSV",
        data=patient_csv_194,
        file_name="Patient_Type_Death_Report.csv",
        mime="text/csv",
        key="patient_type_death_report_download_194"
    )

    st.success(
        "Patient type death report generated successfully!"
    )

else:
    st.warning("No death records available.")

st.info(
    "This report compares recorded death counts by patient type. "
    "It does not establish that hospitalization caused deaths."
)


# Step 195: Patient Death Records by Health Conditions Report

st.divider()

st.header("Patient Death Records by Health Conditions")

health_columns_195 = [
    "PNEUMONIA",
    "DIABETES",
    "HIPERTENSION",
    "OBESITY",
    "ASTHMA",
    "COPD",
    "TOBACCO",
    "CARDIOVASCULAR",
    "RENAL_CHRONIC"
]

health_names_195 = {
    "PNEUMONIA": "Pneumonia",
    "DIABETES": "Diabetes",
    "HIPERTENSION": "Hypertension",
    "OBESITY": "Obesity",
    "ASTHMA": "Asthma",
    "COPD": "COPD",
    "TOBACCO": "Tobacco",
    "CARDIOVASCULAR": "Cardiovascular",
    "RENAL_CHRONIC": "Renal Chronic"
}

health_death_195 = df[
    df["DEATH_STATUS"] == "Death Recorded"
].copy()

health_results_195 = []

for column in health_columns_195:

    valid_data = health_death_195[
        health_death_195[column].isin([1, 2])
    ]

    yes_count = (
        valid_data[column] == 1
    ).sum()

    no_count = (
        valid_data[column] == 2
    ).sum()

    health_results_195.append({
        "Health Condition": health_names_195[column],
        "Yes": int(yes_count),
        "No": int(no_count)
    })

health_summary_195 = pd.DataFrame(
    health_results_195
)

st.subheader("Health Conditions Death Summary")

st.dataframe(
    health_summary_195,
    use_container_width=True
)

fig_health_195 = px.bar(
    health_summary_195,
    x="Health Condition",
    y=["Yes", "No"],
    barmode="group",
    title="Health Conditions Among Patients with Recorded Deaths",
    labels={
        "value": "Number of Patients",
        "variable": "Condition Status"
    }
)

st.plotly_chart(
    fig_health_195,
    use_container_width=True
,
    key="health_condition_death_report_chart_195"
)

health_csv_195 = (
    health_summary_195
    .to_csv(index=False)
    .encode("utf-8")
)

st.download_button(
    label="Download Health Conditions Death Report CSV",
    data=health_csv_195,
    file_name="Health_Conditions_Death_Report.csv",
    mime="text/csv",
    key="health_condition_death_report_download_195"
)

st.success(
    "Health conditions death report generated successfully!"
)

st.info(
    "This report shows recorded health-condition flags among "
    "patients with recorded deaths. It does not identify causes of death."
)



# Step 196: Download Complete Filtered Dataset

st.divider()

st.header("Download Complete Filtered Dataset")

st.write(
    "Download the patient dataset after applying "
    "the dashboard filters."
)

# Check whether filtered data is available
if "filtered_df" in locals() and not filtered_df.empty:

    st.metric(
        "Filtered Patient Records",
        f"{len(filtered_df):,}"
    )

    st.subheader("Filtered Dataset Preview")

    st.dataframe(
        filtered_df.head(10),
        use_container_width=True
    )

    filtered_csv_196 = (
        filtered_df
        .to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="Download Filtered Dataset CSV",
        data=filtered_csv_196,
        file_name="COVID_Filtered_Dataset.csv",
        mime="text/csv",
        key="filtered_dataset_download_196"
    )

    st.success(
        "Filtered dataset is ready for download!"
    )

else:

    st.info(
        "No filtered records are available. "
        "Please check the dashboard filters."
    )




# Step 197: Download Complete COVID-19 Dataset

st.divider()

st.header("Download Complete COVID-19 Dataset")

st.write(
    "Download the complete cleaned COVID-19 patient dataset."
)

if not df.empty:

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Patient Records",
            f"{len(df):,}"
        )

    with col2:
        st.metric(
            "Total Dataset Columns",
            len(df.columns)
        )

    st.subheader("Complete Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    complete_csv_197 = (
        df.to_csv(index=False)
        .encode("utf-8")
    )

    st.download_button(
        label="Download Complete COVID-19 Dataset",
        data=complete_csv_197,
        file_name="Complete_COVID19_Cleaned_Dataset.csv",
        mime="text/csv",
        key="complete_covid_dataset_download_197"
    )

    st.success(
        "Complete COVID-19 dataset is ready for download!"
    )

else:
    st.warning(
        "Dataset is empty. Please check the dataset file."
    )



# Step 198: Dashboard Data Export Summary

st.divider()

st.header("Dashboard Data Export Summary")

export_summary_198 = pd.DataFrame({
    "Export File": [
        "COVID Project Summary",
        "Prediction Results",
        "Monthly Death Report",
        "Yearly Death Report",
        "Patient Death Records",
        "Gender Death Report",
        "Age Group Death Report",
        "Patient Type Death Report",
        "Health Conditions Death Report",
        "Filtered Dataset",
        "Complete COVID-19 Dataset"
    ],
    "File Format": [
        "CSV", "CSV", "CSV", "CSV", "CSV",
        "CSV", "CSV", "CSV", "CSV", "CSV", "CSV"
    ],
    "Status": [
        "Available",
        "Available",
        "Available",
        "Available",
        "Available",
        "Available",
        "Available",
        "Available",
        "Available",
        "Available",
        "Available"
    ]
})

st.subheader("Available Download Reports")

st.dataframe(
    export_summary_198,
    use_container_width=True
,
    hide_index=True
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Export Reports",
        len(export_summary_198)
    )

with col2:
    st.metric(
        "Export Format",
        "CSV"
    )

export_summary_csv_198 = (
    export_summary_198
    .to_csv(index=False)
    .encode("utf-8")
)

st.download_button(
    label="Download Export Summary CSV",
    data=export_summary_csv_198,
    file_name="COVID_Export_Summary.csv",
    mime="text/csv",
    key="export_summary_download_198"
)

st.success(
    "Dashboard export summary generated successfully!"
)


# Note: Ye summary available export sections ki list hai; ye har report file ki actual existence verify nahi karti.



# Step 199: Dashboard Project Information

st.divider()

st.header("COVID-19 Dashboard Project Information")

st.subheader("Project Details")

project_details_199 = {
    "Project Name": "COVID-19 Data Analytics Dashboard",
    "Project Type": "Data Science and Machine Learning",
    "Programming Language": "Python",
    "Dashboard Framework": "Streamlit",
    "Data Analysis": "Pandas and NumPy",
    "Data Visualization": "Plotly and Matplotlib",
    "Machine Learning Algorithm": "Logistic Regression",
    "Model Accuracy": "75.32%",
    "Training Method": "80% Training and 20% Testing",
    "Project Year": "2026"
}

project_info_199 = pd.DataFrame(
    list(project_details_199.items()),
    columns=["Project Detail", "Information"]
)

st.dataframe(
    project_info_199,
    use_container_width=True
,
    hide_index=True
)

st.subheader("Project Main Components")

components_199 = [
    "Dataset Collection",
    "Data Cleaning",
    "Exploratory Data Analysis",
    "Data Visualization",
    "Patient Health Analysis",
    "Death Records Analysis",
    "Machine Learning",
    "Model Evaluation",
    "Prediction Results",
    "CSV Report Downloads"
]

for index, component in enumerate(components_199, start=1):
    st.write(f"{index}. {component}")

st.success(
    "Project information displayed successfully!"
)

st.info(
    "This dashboard is an educational data analytics project. "
    "Its machine learning predictions are not medical diagnoses."
)


# Step 200: Final Dashboard Completion & Project Overview

st.divider()

st.title("COVID-19 Dashboard - Final Overview")

st.write(
    "Welcome to the final overview of our "
    "COVID-19 Data Analytics and Machine Learning Project."
)

# Project Statistics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Patients",
        f"{len(df):,}"
    )

with col2:
    st.metric(
        "Model Accuracy",
        "75.32%"
    )

with col3:
    st.metric(
        "Total Features",
        "7"
    )

st.divider()

# Project Achievements
st.subheader("Project Achievements")

achievements_200 = [
    "COVID-19 Dataset Analysis",
    "Data Cleaning and Preprocessing",
    "Patient Demographics Analysis",
    "Health Conditions Analysis",
    "Death Records Analysis",
    "Interactive Data Visualizations",
    "Machine Learning Model",
    "Model Performance Evaluation",
    "Prediction Results",
    "CSV Report Downloads"
]

for achievement in achievements_200:
    st.write(f"✓ {achievement}")

st.divider()

# Final Message
st.success(
    "Congratulations! Your COVID-19 Data Analytics "
    "and Machine Learning Dashboard is ready!"
)

st.info(
    "This project is developed for educational purposes. "
    "Machine learning predictions are not medical diagnoses."
)

st.markdown(
    """
    <div style="text-align: center; padding: 20px;">
        <h3 style="color: #1F4E79;">
            COVID-19 Data Analytics Dashboard
        </h3>
        <p>Developed using Python, Pandas, Plotly and Streamlit</p>
        <p>Educational Project  | TARIQ KK | 2026</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.balloons()











# st.divider()

# st.markdown("""
# <div style="text-align: center; padding: 20px;">
#     <h3 style="color: #1F4E79;">
#         COVID-19 Data Analytics Dashboard
#     </h3>
#     <p>Exploratory Data Analysis & Machine Learning</p>
#     <p>Developed using Python, Pandas, Plotly and Streamlit</p>
#     <p style="font-size: 13px; color: gray;">
#         Educational Project | 2026
#     </p>
# </div>
# """, unsafe_allow_html=True)




# cd "C:\Users\Admin\Downloads\SMIT-096-Ai-B5-2026(Zarq)B 3 4 to 5\data set testing\COVID_EDA_Project"


# streamlit run COVID_Dashboard/dashboard.py












































   
   