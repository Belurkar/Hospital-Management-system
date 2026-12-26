
# 🏥 Hospital Management System

A beginner-friendly full stack web application for managing patient records in a small private hospital. It replaces paper files with a simple screen for the receptionist.

Built as a project for Innomatics Research Labs, 2026.

## Features
- View all patients and the total count
- Search a patient by ID
- Filter by gender, blood group, disease or admission status
- Register a new patient
- Update a patient's details
- Delete a patient record after confirmation

## Technologies
| Technology | Purpose |
|---|---|
| Streamlit | Frontend user interface |
| FastAPI | Backend API |
| requests | Connects the frontend to the backend |
| Uvicorn | Runs the FastAPI server |

## Project structure
    hospital_project/
    ├── backend/
    │   ├── main.py
    │   └── requirements.txt
    ├── frontend/
    │   ├── app.py
    │   └── requirements.txt
    └── README.md

## How to run (Windows)
Open a terminal in the project folder and set up once:

    python -m venv venv
    venv\Scripts\activate
    pip install -r backend/requirements.txt -r frontend/requirements.txt

If PowerShell blocks activation, run this first:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

**Terminal 1 (backend):**

    cd backend
    python -m uvicorn main:app --reload

**Terminal 2 (frontend):** activate the virtual environment again, then:

    cd frontend
    python -m streamlit run app.py

- Application: http://localhost:8501
- API documentation (Swagger): http://127.0.0.1:8000/docs

## API routes
| Method | Route | Purpose |
|---|---|---|
| GET | `/` | Check that the API is running |
| GET | `/patients` | Get all patients |
| GET | `/patients/{patient_id}` | Get one patient |
| GET | `/patients/filter` | Filter using query parameters |
| POST | `/patients` | Register a patient |
| PUT | `/patients/{patient_id}` | Update a patient |
| DELETE | `/patients/{patient_id}` | Delete a patient |

## Patient fields
`id`, `patient_name`, `age`, `gender`, `blood_group`, `disease`, `doctor`, `room_type`, `admission_status`

Example filter: `/patients/filter?gender=Male&admission_status=Admitted`

## Limitations
- Data is stored in a Python list, so changes are lost when the backend restarts.
- There is no login or database. Use sample data only, not real patient records.
