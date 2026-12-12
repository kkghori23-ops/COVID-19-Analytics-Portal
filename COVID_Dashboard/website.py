
# # =====================================================
# # STEP 202.2: Import Streamlit Library
# # =====================================================

# import streamlit as st

# # https://covid-analytics-dashboard.streamlit.app
# # Is link ko share karne par doosre log bhi dashboard dekh sakenge.

# # =====================================================
# # STEP 202.3: Configure Website Page
# # =====================================================

# st.set_page_config(
#     page_title="COVID-19 Analytics",
#     page_icon="🦠",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )


# # =====================================================
# # STEP 202.4: Add Custom CSS Styling
# # =====================================================

# st.markdown(
#     """
#     <style>

#     /* Main Website Background */

#     .stApp {
#         background-color: #F5F7FA;
#     }

#     /* Professional Main Heading */

#     .main-title {
#         color: #123B63;
#         font-size: 40px;
#         font-weight: bold;
#         text-align: center;
#         letter-spacing: 1px;
#         background-color: #E8EFF7;
#         padding: 20px;
#         border-radius: 12px;
#         box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
#     }

#     /* Welcome Banner */

#     .welcome-banner {
#         background-color: #123B63;
#         padding: 35px;
#         border-radius: 15px;
#         text-align: center;
#         margin-top: 20px;
#         margin-bottom: 20px;
#     }

#     .welcome-banner h1 {
#         color: white;
#         font-size: 36px;
#     }

#     .welcome-banner p {
#         color: white;
#         font-size: 18px;
#     }

#     /* Sidebar Styling */

#     [data-testid="stSidebar"] {
#         background-color: #E8EFF7;
#         border-right: 2px solid #D1DCE8;
#     }

#     /* Navigation Styling */

#     [data-testid="stSidebar"] .stRadio label {
#         color: #123B63;
#         font-size: 16px;
#         font-weight: 600;
#     }

#     /* Footer Styling */

#     .footer {
#         text-align: center;
#         color: #123B63;
#         font-size: 14px;
#         padding: 15px;
#     }

#     </style>
#     """,
#     unsafe_allow_html=True
# )


# # =====================================================
# # STEP 202.5: Create Website Header
# # =====================================================

# st.markdown(
#     '<h1 class="main-title">COVID-19 Analytics Portal</h1>',
#     unsafe_allow_html=True
# )

# st.markdown(
#     "Data Analysis | Visualization | Insights"
# )


# # =====================================================
# # STEP 202.6: Create Sidebar Navigation
# # =====================================================

# st.sidebar.title("COVID-19 Portal")

# st.sidebar.markdown("---")

# selected_page = st.sidebar.radio(
#     "Navigate Pages",
#     [
#         "Home",
#         "Dashboard",
#         "About"
#     ]
# )


# # =====================================================
# # STEP 204.4: Home Page Welcome Banner
# # =====================================================

# # if selected_page == "Home":

# #     # Welcome Banner

# #     st.markdown(
# #         """
# #         <div class="welcome-banner">

# #             <h1>Welcome to COVID-19 Analytics</h1>

# #             <p>
# #                 Explore COVID-19 Data, Statistics and Insights
# #             </p>

# #         </div>
# #         """,
# #         unsafe_allow_html=True
# #     )


# # =====================================================
# # STEP 204.7: HTML Rendering Test
# # =====================================================

# # if selected_page == "Home":

# #     st.markdown(
# #         "<h1 style='color: blue;'>HTML TEST</h1>",
# #         unsafe_allow_html=True
# #     )

# #     st.success("HTML rendering is working!")

# #     st.write("About Our Platform")


# #     # About Our Platform

# #     st.subheader("About Our Platform")

# #     st.write(
# #         """
# #         Welcome to our COVID-19 Data Analytics Website.

# #         This platform provides interactive data analysis,
# #         visualizations and statistical insights about COVID-19.

# #         Explore patient statistics, health conditions,
# #         age distribution and other important information.
# #         """
# #     )


# # STEP 204.8: Home Page Welcome Banner

# if selected_page == "Home":

#     st.markdown(
#         """
#         <div class="welcome-banner">

#             <h1>Welcome to COVID-19 Analytics</h1>

#             <p>
#                 Explore COVID-19 Data, Statistics and Insights
#             </p>

#         </div>
#         """,
#         unsafe_allow_html=True
#     )

#     st.subheader("About Our Platform")

#     st.write(
#         """
#         Welcome to our COVID-19 Data Analytics Website.

#         This platform provides interactive data analysis,
#         visualizations and statistical insights about COVID-19.

#         Explore patient statistics, health conditions,
#         age distribution and other important information.
#         """
#     )


# # if selected_page == "Home":

# #     st.markdown(
# #         "<h1 style='color: blue;'>WELCOME TEST</h1>",
# #         unsafe_allow_html=True
# #     )

# #     st.success("HTML is working!")

# #     st.subheader("About Our Platform")



# # =====================================================
# # STEP 202.8: Create Dashboard Page
# # =====================================================

# elif selected_page == "Dashboard":

#     st.header("COVID-19 Dashboard")

#     st.info(
#         "Our complete COVID-19 Dashboard "
#         "will be integrated here."
#     )


# # =====================================================
# # STEP 202.9: Create About Page
# # =====================================================

# elif selected_page == "About":

#     st.header("About Our Project")

#     st.write(
#         """
#         This project analyzes COVID-19 patient data
#         using Python, Pandas, NumPy and Plotly.

#         Our goal is to understand patient statistics,
#         health conditions and COVID-19 trends.
#         """
#     )


# # =====================================================
# # STEP 202.10: Create Website Footer
# # =====================================================

# # st.markdown("---")

# # st.markdown(
# #     """
# #     <div class="footer">

# #         <p>COVID-19 Analytics Project | TARIQ KK | 2026</p>

# #         <p>Developed using Python and Streamlit</p>

# #     </div>
# #     """,
# #     unsafe_allow_html=True
# # )

# # STEP 202.10: Create Website Footer

# st.markdown("---")

# st.caption("COVID-19 Analytics Project | TARIQ KK | 2026")

# st.caption("Developed using Python and Streamlit")









# # Run karne ka command
# # PowerShell mein:

# # cd "C:\Users\Admin\Downloads\COVID_EDA_Project\COVID_Dashboard"

# # streamlit run website.py



# =====================================================
# STEP 202.2: Import Streamlit Library
# =====================================================

import streamlit as st
import requests

# =====================================================
# STEP 205: Connect Cloudflare FastAPI
# =====================================================

API_URL = "https://withered-breeze-e62e.covid-analytics-tkk.workers.dev"


# =====================================================
# STEP 206: Check FastAPI Connection
# =====================================================

def check_api_connection():

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=10
        )

        if response.status_code == 200:
            return True

        return False

    except requests.RequestException:
        return False
    
    
# =====================================================
# STEP 208: Get COVID-19 Statistics from FastAPI
# =====================================================

def get_covid_statistics():

    try:
        response = requests.get(
            f"{API_URL}/statistics",
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        return None

    except requests.RequestException:
        return None


# =====================================================
# STEP 202.3: Configure Website Page
# =====================================================

st.set_page_config(
    page_title="COVID-19 Analytics",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="expanded"
)





# =====================================================
# STEP 207: Display API Connection Status
# =====================================================

if check_api_connection():

    st.sidebar.success("FastAPI Connected Successfully!")

else:

    st.sidebar.error("FastAPI Connection Failed!")




# =====================================================
# STEP 209: Fetch COVID-19 Statistics
# =====================================================

covid_stats = get_covid_statistics()

if covid_stats is not None:

    st.sidebar.success("Statistics API Connected!")

    st.sidebar.subheader("COVID-19 API Statistics")

    st.sidebar.write(
        "Total Patients:",
        covid_stats["total_patients"]
    )

    st.sidebar.write(
        "Female Patients:",
        covid_stats["female_patients"]
    )

    st.sidebar.write(
        "Male Patients:",
        covid_stats["male_patients"]
    )

    st.sidebar.write(
        "Hospitalized:",
        covid_stats["hospitalized_patients"]
    )

    st.sidebar.write(
        "Deaths Recorded:",
        covid_stats["death_recorded"]
    )

else:

    st.sidebar.warning("Statistics API Unavailable!")


# =====================================================
# STEP 202.4: Add Custom CSS Styling
# =====================================================

st.markdown(
    """
    <style>

    /* Main Website Background */

    .stApp {
        background-color: #F5F7FA;
    }

    /* Main Website Heading */

    .main-title {
        color: #123B63;
        font-size: 40px;
        font-weight: bold;
        text-align: center;
        letter-spacing: 1px;
        background-color: #E8EFF7;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }

    /* Website Subtitle */

    .subtitle {
        text-align: center;
        color: #45627F;
        font-size: 18px;
        margin-bottom: 25px;
    }

    /* Welcome Banner */

    .welcome-banner {
        background-color: #123B63;
        padding: 35px;
        border-radius: 15px;
        text-align: center;
        margin-top: 20px;
        margin-bottom: 25px;
    }

    .welcome-banner h1 {
        color: white !important;
        font-size: 36px;
    }

    .welcome-banner p {
        color: white !important;
        font-size: 18px;
    }

    /* Sidebar Styling */

    [data-testid="stSidebar"] {
        background-color: #E8EFF7;
        border-right: 2px solid #D1DCE8;
    }

    /* Sidebar Navigation */

    [data-testid="stSidebar"] .stRadio label {
        color: #123B63;
        font-size: 16px;
        font-weight: 600;
    }

    /* Section Heading */

    h2, h3 {
        color: #123B63;
    }

    /* Footer Styling */

    .footer {
        text-align: center;
        color: #123B63;
        font-size: 14px;
        padding: 15px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =====================================================
# STEP 202.5: Create Website Header
# =====================================================

st.markdown(
    '<h1 class="main-title">COVID-19 Analytics Portal</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Data Analysis | Visualization | Insights</p>',
    unsafe_allow_html=True
)


# =====================================================
# STEP 202.6: Create Sidebar Navigation
# =====================================================

st.sidebar.title("🦠 COVID-19 Portal")

st.sidebar.markdown("---")

selected_page = st.sidebar.radio(
    "Navigate Pages",
    [
        "Home",
        "Dashboard",
        "About"
    ],
    key="website_navigation"
)

# =====================================================
# STEP 204.8: Home Page
# =====================================================

if selected_page == "Home":

    st.info(
        """
        WELCOME TO COVID-19 ANALYTICS

        Explore COVID-19 Data, Statistics and Insights
        """
    )

    st.subheader("About Our Platform")

    st.write(
        """
        Welcome to our COVID-19 Data Analytics Website.

        This platform provides interactive data analysis,
        visualizations and statistical insights about COVID-19.

        Explore patient statistics, health conditions,
        age distribution and other important information.
        """
    )

    st.subheader("Explore Our Platform")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("Data Analysis")

    with col2:
        st.info("Data Visualization")

    with col3:
        st.info("Machine Learning")


# =====================================================
# STEP 202.8: Dashboard Page
# =====================================================

# =====================================================
# STEP 13: Integrate Complete COVID-19 Dashboard
# =====================================================

if selected_page == "Dashboard":

    import runpy
    from pathlib import Path

    st.header("COVID-19 Dashboard")

    dashboard_file = Path(__file__).resolve().parent / "dashboard_web.py"

    if dashboard_file.exists():

        runpy.run_path(str(dashboard_file))

    else:

        st.error("dashboard_web.py file not found!")


# =====================================================
# STEP 202.9: About Page
# =====================================================

if selected_page == "About":

    st.header("About Our Project")

    st.write(
        """
        This project analyzes COVID-19 patient data
        using Python, Pandas, NumPy and Plotly.

        Our goal is to understand patient statistics,
        health conditions and COVID-19 trends.
        """
    )

    st.markdown("---")

    st.subheader("Project Technologies")

    st.write(
        """
        - Python
        - Pandas
        - NumPy
        - Matplotlib
        - Plotly
        - Streamlit
        - Machine Learning
        """
    )


# # =====================================================
# # STEP 202.10: Create Website Footer
# # =====================================================

# st.markdown("---")

# st.caption(
#     "COVID-19 Analytics Project | TARIQ KK | 2026"
# )

# st.caption(
#     "Developed using Python and Streamlit"
# )

st.markdown(
    """
    <div class="footer">
        <b>COVID-19 Analytics Project | TARIQ KK | 2026</b>
        <br>
        <b>Developed using Python and Streamlit</b>
    </div>
    """,
    unsafe_allow_html=True
)