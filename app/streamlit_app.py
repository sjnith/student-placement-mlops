import streamlit as st
import requests

st.title("Student Placement Prediction System")
st.write("Enter student details to predict placement status.")

# Input fields
cgpa = st.slider("CGPA", 0.0, 10.0, 8.0)
internships = st.number_input("Number of Internships", 0, 10, 1)
projects = st.number_input("Number of Projects", 0, 20, 2)
coding_skills = st.slider("Coding Skills (1-10)", 1, 10, 7)
communication_skills = st.slider("Communication Skills (1-10)", 1, 10, 7)

if st.button("Predict Placement"):
    data = {
        "cgpa": cgpa,
        "internships": internships,
        "projects": projects,
        "coding_skills": coding_skills,
        "communication_skills": communication_skills
    }
    
    try:
        response = requests.post("http://localhost:8000/predict", json=data)
        if response.status_code == 200:
            result = response.json()["prediction"]
            if result == "Placed":
                st.success(f"Prediction: {result} 🎉")
            else:
                st.error(f"Prediction: {result}")
        else:
            st.error("Error connecting to prediction API")
    except requests.exceptions.ConnectionError:
         st.error("Could not connect to the API. Is FastAPI running on port 8000?")
