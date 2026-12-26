from fastapi import FastAPI, Body, Query

# Create the FastAPI app
app = FastAPI(title="Hospital Management API",
              description="CRUD API to manage patient records")

# Patient data stored in memory (resets when the server restarts)
patients = [
    {"id": 1, "patient_name": "Ravi Kumar", "age": 34, "gender": "Male",
     "blood_group": "O+", "disease": "Fever", "doctor": "Dr. Sharma",
     "room_type": "General", "admission_status": "Admitted"},
    {"id": 2, "patient_name": "Priya Singh", "age": 28, "gender": "Female",
     "blood_group": "A+", "disease": "Diabetes", "doctor": "Dr. Mehta",
     "room_type": "Private", "admission_status": "Under Observation"},
    {"id": 3, "patient_name": "Arjun Reddy", "age": 45, "gender": "Male",
     "blood_group": "B+", "disease": "BP", "doctor": "Dr. Rao",
     "room_type": "Semi-Private", "admission_status": "Admitted"},
    {"id": 4, "patient_name": "Lakshmi Devi", "age": 60, "gender": "Female",
     "blood_group": "AB+", "disease": "Arthritis", "doctor": "Dr. Sharma",
     "room_type": "ICU", "admission_status": "Admitted"},
    {"id": 5, "patient_name": "Mohammed Aslam", "age": 38, "gender": "Male",
     "blood_group": "O-", "disease": "Typhoid", "doctor": "Dr. Khan",
     "room_type": "General", "admission_status": "Discharged"},
]


# Home route
@app.get("/")
def home():
    return {"message": "Hospital Management API is running!"}


# Get all patients
@app.get("/patients")
def get_patients():
    if len(patients) == 0:
        return {"message": "No patients found"}
    return patients


# Filter patients using query parameters.
# This must be ABOVE /patients/{patient_id}, otherwise FastAPI
# treats the word "filter" as a patient_id.
@app.get("/patients/filter")
def filter_patients(gender: str = Query(None),
                    blood_group: str = Query(None),
                    disease: str = Query(None),
                    admission_status: str = Query(None)):
    result = []
    for patient in patients:
        if gender and patient["gender"] != gender:
            continue
        if blood_group and patient["blood_group"] != blood_group:
            continue
        # lower() makes "fever" match "Fever"
        if disease and patient["disease"].lower() != disease.lower():
            continue
        if admission_status and patient["admission_status"] != admission_status:
            continue
        result.append(patient)
    return result


# Get one patient by ID
@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):
    for patient in patients:
        if patient["id"] == patient_id:
            return patient
    return {"message": f"Patient with ID {patient_id} not found"}


# Register a new patient
@app.post("/patients")
def add_patient(new_patient: dict = Body()):
    # Do not allow two patients with the same ID
    for patient in patients:
        if patient["id"] == new_patient["id"]:
            return {"message": f"Patient ID {new_patient['id']} already exists"}
    patients.append(new_patient)
    return {"message": "Patient registered successfully", "patient": new_patient}


# Update a patient
@app.put("/patients/{patient_id}")
def update_patient(patient_id: int, updated_data: dict = Body()):
    for patient in patients:
        if patient["id"] == patient_id:
            patient.update(updated_data)
            patient["id"] = patient_id  # the ID must never change
            return {"message": "Patient updated successfully", "patient": patient}
    return {"message": f"Patient with ID {patient_id} not found"}


# Delete a patient
@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int):
    for patient in patients:
        if patient["id"] == patient_id:
            patients.remove(patient)
            return {"message": "Patient deleted successfully", "patient": patient}
    return {"message": f"Patient with ID {patient_id} not found"}