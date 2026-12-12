\# COVID-19 Analytics Portal

\## API Documentation



---



\## 1. Introduction



The COVID-19 Analytics API is the backend component of the COVID-19 Analytics Portal.



It is developed using FastAPI and deployed on Cloudflare Workers.



The API provides COVID-19 summary statistics, health-check functionality, and interactive API documentation.



\## 2. Technologies Used



| Technology | Purpose |

|---|---|

| Python | Backend programming |

| FastAPI | API development |

| Cloudflare Workers | Backend deployment |

| Workers Python Runtime | Python execution |

| Swagger UI | API documentation |

| Streamlit | Frontend integration |



\## 3. API Base URL



\*\*Production API:\*\*



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev



\## 4. Available API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Welcome message |

| GET | `/health` | API health status |

| GET | `/statistics` | COVID-19 summary statistics |

| GET | `/docs` | Interactive Swagger documentation |



---



\## 5. Home Endpoint



\*\*Endpoint:\*\* `/`



\*\*Method:\*\* GET



\*\*Purpose:\*\* Returns a welcome message and API running status.



\### Example Response



```json

{

&nbsp; "message": "Welcome to COVID-19 Analytics API",

&nbsp; "status": "Running Successfully"

}

```



---



\## 6. Health Check Endpoint



\*\*Endpoint:\*\* `/health`



\*\*Method:\*\* GET



\*\*Purpose:\*\* Checks whether the API is running properly.



\### Example Response



```json

{

&nbsp; "status": "Healthy"

}

```



---



\## 7. COVID-19 Statistics Endpoint



\*\*Endpoint:\*\* `/statistics`



\*\*Method:\*\* GET



\*\*Purpose:\*\* Returns predefined COVID-19 summary statistics.



\### Example Response



```json

{

&nbsp; "total\_patients": 236526,

&nbsp; "female\_patients": 107023,

&nbsp; "male\_patients": 129503,

&nbsp; "outpatients": 99882,

&nbsp; "hospitalized\_patients": 136644,

&nbsp; "death\_recorded": 75965,

&nbsp; "no\_death\_recorded": 160561,

&nbsp; "average\_age": 52.62

}

```



\### Response Fields



| Field | Description |

|---|---|

| total\_patients | Total patient records |

| female\_patients | Female patient records |

| male\_patients | Male patient records |

| outpatients | Outpatient records |

| hospitalized\_patients | Hospitalized patient records |

| death\_recorded | Recorded death records |

| no\_death\_recorded | Records without recorded deaths |

| average\_age | Average patient age |



\*\*Note:\*\* The statistics in the current API implementation are predefined values in the Python code. They are not dynamically calculated from the CSV file on each request.



---



\## 8. Interactive API Documentation



FastAPI automatically generates interactive API documentation using Swagger UI.



\*\*Swagger Documentation:\*\*



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/docs



Users can:



\- View available endpoints.

\- Read endpoint descriptions.

\- Execute API requests.

\- Inspect JSON responses.



---



\## 9. Cloudflare Workers Integration



The API is deployed using Cloudflare Workers.



The application uses:



\- FastAPI for defining API routes.

\- `WorkerEntrypoint` for the Cloudflare Worker entry point.

\- `asgi.fetch()` to connect the FastAPI application with incoming Worker requests.



\### Request Workflow



```text

&nbsp;        CLIENT REQUEST

&nbsp;               |

&nbsp;               v

&nbsp;      CLOUDFLARE WORKER

&nbsp;               |

&nbsp;               v

&nbsp;        WORKER ENTRYPOINT

&nbsp;               |

&nbsp;               v

&nbsp;         FASTAPI APP

&nbsp;               |

&nbsp;       +-------+-------+

&nbsp;       |       |       |

&nbsp;       v       v       v

&nbsp;       /      /health  /statistics

&nbsp;       |       |       |

&nbsp;       +-------+-------+

&nbsp;               |

&nbsp;               v

&nbsp;         JSON RESPONSE

```



---



\## 10. Streamlit Frontend Integration



The Streamlit frontend communicates with the deployed API.



The integration supports:



\- Checking API connectivity.

\- Checking backend health.

\- Retrieving summary statistics.

\- Displaying API connection status.



The frontend and backend are deployed separately.



---



\## 11. API Testing



The following endpoints can be tested using a browser or an API testing tool.



\*\*Home:\*\*



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/



\*\*Health:\*\*



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/health



\*\*Statistics:\*\*



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/statistics



\*\*Swagger UI:\*\*



https://withered-breeze-e62e.covid-analytics-tkk.workers.dev/docs



---



\## 12. Error Handling



The API uses HTTP responses to communicate request results.



Common HTTP status codes include:



| Status Code | Meaning |

|---|---|

| 200 | Request successful |

| 404 | Endpoint not found |

| 500 | Internal server error |



---



\## 13. Future Improvements



Possible future improvements include:



1\. Retrieve statistics dynamically from the cleaned dataset.

2\. Add more analytical API endpoints.

3\. Improve error handling.

4\. Add automated testing.

5\. Implement structured logging.

6\. Add API authentication if required.



---



\## 14. Disclaimer



This API is developed for educational, analytical, and demonstration purposes.



The provided statistics and machine learning results are not intended for medical diagnosis or clinical decision-making.



---



\## Developer



\*\*TARIQ KK\*\*



COVID-19 Analytics Portal  

2026

