import streamlit as st
import requests

# Address of the FastAPI backend
API_URL = "http://127.0.0.1:8000"

# Custom CSS: white background, sky blue headings and field names
st.markdown("""
<style>
    /* White background for the page, top bar and sidebar */
    .stApp, [data-testid="stHeader"], [data-testid="stSidebar"] {
        background-color: #FFFFFF;
    }

    /* Normal text in dark blue so it stays readable */
    .stApp p, .stApp li {
        color: #304B8E;
    }

    /* Sky blue headings */
    .stApp h1, .stApp h2, .stApp h3 {
        color: #83D7EA;
    }

    /* Sky blue field names (Patient name, Age, Gender...) */
    [data-testid="stWidgetLabel"] p {
        color: #83D7EA;
        font-weight: 600;
    }

    /* Buttons */
    .stButton button {
        background-color: #83D7EA;
        border: none;
    }
    .stButton button p {
        color: #304B8E;
        font-weight: 600;
    }

    /* Readable text on the main page */
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] [data-testid="stWidgetLabel"] * { color: #14213D !important; }

/* White input boxes */
[data-testid="stMain"] [data-baseweb="input"],
[data-testid="stMain"] [data-baseweb="base-input"],
[data-testid="stMain"] [data-baseweb="select"] > div,
[data-testid="stMain"] input,
[data-testid="stNumberInput"] button {
    background-color: #FFFFFF !important;
    color: #14213D !important;
    -webkit-text-fill-color: #14213D;
}
[data-baseweb="select"] * { color: #14213D !important; }

/* Dropdown list */
[data-baseweb="popover"] ul { background-color: #FFFFFF !important; }
[data-baseweb="popover"] li { color: #14213D !important; }

</style>
""", unsafe_allow_html=True)
# Dropdown options
GENDERS = ["Male", "Female", "Other"]
BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
ROOM_TYPES = ["General", "Semi-Private", "Private", "ICU"]
STATUSES = ["Admitted", "Discharged", "Under Observation"]


# Input fields shared by the Register and Update pages
def patient_form():
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Patient name")
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        gender = st.selectbox("Gender", GENDERS)
        blood_group = st.selectbox("Blood group", BLOOD_GROUPS)
    with col2:
        disease = st.text_input("Disease")
        doctor = st.text_input("Doctor assigned")
        room_type = st.selectbox("Room type", ROOM_TYPES)
        status = st.selectbox("Admission status", STATUSES)
    return {"patient_name": name, "age": age, "gender": gender,
            "blood_group": blood_group, "disease": disease, "doctor": doctor,
            "room_type": room_type, "admission_status": status}


# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Go to", [
    "🏠 Home", "📋 View All Patients", "🔍 Search Patient", "🔎 Filter Patients",
    "➕ Register New Patient", "✏️ Update Patient", "🗑️ Delete Patient"])

st.title("🏥 Hospital Management System")

if page == "🏠 Home":
    st.subheader("Welcome, receptionist!")
    st.write("Register, view, search, filter, update and delete patient "
             "records. Choose a page from the sidebar to begin.")

elif page == "📋 View All Patients":
    st.header("All patients")
    if st.button("Load patients"):
        data = requests.get(f"{API_URL}/patients").json()
        # A dictionary means the backend sent a message (empty list)
        if isinstance(data, dict):
            st.warning(data["message"])
        else:
            st.success(f"Total patients: {len(data)}")
            st.dataframe(data, hide_index=True)

elif page == "🔍 Search Patient":
    st.header("Search patient by ID")
    patient_id = st.number_input("Patient ID", min_value=1, step=1)
    if st.button("Search"):
        data = requests.get(f"{API_URL}/patients/{patient_id}").json()
        if "message" in data:
            st.error(data["message"])
        else:
            st.success("Patient found")
            st.json(data)

elif page == "🔎 Filter Patients":
    st.header("Filter patients")
    gender = st.selectbox("Gender", ["All"] + GENDERS)
    blood_group = st.selectbox("Blood group", ["All"] + BLOOD_GROUPS)
    disease = st.text_input("Disease")
    status = st.selectbox("Admission status", ["All"] + STATUSES)
    if st.button("Apply filters"):
        # Send only the filters the user actually chose
        params = {}
        if gender != "All":
            params["gender"] = gender
        if blood_group != "All":
            params["blood_group"] = blood_group
        if disease.strip():
            params["disease"] = disease.strip()
        if status != "All":
            params["admission_status"] = status
        data = requests.get(f"{API_URL}/patients/filter", params=params).json()
        if data:
            st.info(f"{len(data)} patient(s) matched")
            st.dataframe(data, hide_index=True)
        else:
            st.warning("No patients match these filters")

elif page == "➕ Register New Patient":
    st.header("Register new patient")
    patient_id = st.number_input("Patient ID", min_value=1, step=1)
    details = patient_form()
    if st.button("Register patient"):
        if not (details["patient_name"] and details["disease"] and details["doctor"]):
            st.error("Please fill in the name, disease and doctor")
        else:
            details["id"] = patient_id
            data = requests.post(f"{API_URL}/patients", json=details).json()
            if "patient" in data:
                st.success(data["message"])
            else:
                st.error(data["message"])

elif page == "✏️ Update Patient":
    st.header("Update patient")
    st.write("Fill in all the fields. They replace the current details.")
    patient_id = st.number_input("Patient ID to update", min_value=1, step=1)
    details = patient_form()
    if st.button("Update patient"):
        if not (details["patient_name"] and details["disease"] and details["doctor"]):
            st.error("Please fill in the name, disease and doctor")
        else:
            data = requests.put(f"{API_URL}/patients/{patient_id}", json=details).json()
            if "patient" in data:
                st.success(data["message"])
            else:
                st.error(data["message"])

elif page == "🗑️ Delete Patient":
    st.header("Delete patient")
    patient_id = st.number_input("Patient ID to delete", min_value=1, step=1)
    st.warning(f"This will permanently delete patient ID {patient_id}.")
    confirm = st.checkbox("I confirm", key=f"confirm_{patient_id}")
    if st.button("Delete patient"):
        if not confirm:
            st.error("Tick 'I confirm' first")
        else:
            data = requests.delete(f"{API_URL}/patients/{patient_id}").json()
            if "patient" in data:
                st.success(data["message"])
            else:
                st.error(data["message"])