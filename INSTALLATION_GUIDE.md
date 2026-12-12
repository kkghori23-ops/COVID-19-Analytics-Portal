\# COVID-19 Analytics Portal

\## Installation Guide



This guide explains how to set up and run the COVID-19 Analytics Portal on a Windows computer.



---



\## 1. System Requirements



The following software is required:



| Software | Installed Version |

|---|---|

| Operating System | Windows |

| Python | 3.14.5 |

| pip | 26.3 |

| Git | Required |

| Code Editor | Visual Studio Code (Recommended) |



---



\## 2. Download the Project



Clone the GitHub repository:



```powershell

git clone https://github.com/kkghori23-ops/COVID-19-Analytics-Portal.git

```



Navigate to the project directory:



```powershell

cd COVID-19-Analytics-Portal

```



---



\## 3. Create a Virtual Environment



Create a Python virtual environment:



```powershell

python -m venv venv

```



Activate the environment:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



If activation is successful, the terminal will display `(venv)`.



---



\## 4. Upgrade pip



Run:



```powershell

python -m pip install --upgrade pip

```



---



\## 5. Install Project Dependencies



Install the required Python libraries:



```powershell

pip install -r requirements.txt

```



The project uses libraries including:



\- Pandas

\- NumPy

\- Streamlit

\- Plotly

\- Matplotlib

\- FastAPI

\- Uvicorn

\- Requests



---



\## 6. Run the Streamlit Dashboard



Navigate to the dashboard directory:



```powershell

cd COVID\_Dashboard

```



Start the application:



```powershell

streamlit run website.py

```



The dashboard will open in your default web browser.



Local address:



```text

http://localhost:8501

```



---



\## 7. Run the Local FastAPI Backend



Open another PowerShell terminal.



Navigate to the project root directory:



```powershell

cd COVID\_EDA\_Project

```



Start the FastAPI application:



```powershell

uvicorn main:app --reload

```



Local API address:



```text

http://127.0.0.1:8000

```



API documentation:



```text

http://127.0.0.1:8000/docs

```



---



\## 8. Project Deployment



The project uses the following deployment services:



| Component | Platform |

|---|---|

| Frontend Dashboard | Streamlit Community Cloud |

| FastAPI Backend | Cloudflare Workers |

| Source Code | GitHub |



Live Dashboard:



https://covid-19-analytics-app-tkkghori.streamlit.app/



API Documentation:



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/docs



---



\## 9. Troubleshooting



\### Python is not recognized



Check Python installation:



```powershell

python --version

```



\### pip is not recognized



Check pip:



```powershell

python -m pip --version

```



\### Virtual environment activation error



Run:



```powershell

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

```



Then activate the environment again:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### Missing Python library



Install the missing library using:



```powershell

pip install library-name

```



---



\## 10. Important Notes



\- Use a virtual environment to manage project dependencies.

\- Install all required libraries before running the application.

\- Keep the dataset in the correct project directory.

\- The local FastAPI application and deployed Cloudflare Worker are separate deployments.

\- Python package compatibility may vary by Python version.



---



\*\*Project:\*\* COVID-19 Analytics Portal  

\*\*Developer:\*\* Tariq KK  

\*\*Year:\*\* 2026

