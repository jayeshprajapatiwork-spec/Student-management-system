import streamlit as st
import requests
import pandas as pd

BASE_URL = "http://localhost:8081/students"

st.set_page_config(page_title="Student Management System")

st.title("🎓 Student Management System")

# -------------------------
# Add Student
# -------------------------

st.header("Add Student")

with st.form("student_form"):
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    course = st.text_input("Course")

    submitted = st.form_submit_button("Add Student")

    if submitted:
        payload = {
            "name": name,
            "age": age,
            "course": course
        }

        response = requests.post(BASE_URL, json=payload)

        if response.status_code in [200, 201]:
            st.success("Student Added Successfully")
        else:
            st.error(f"Failed to Add Student ({response.status_code})")

# -------------------------
# View Students
# -------------------------

st.header("All Students")

if st.button("Load Students"):
    response = requests.get(BASE_URL)

    if response.status_code == 200:
        students = response.json()

        if students:
            df = pd.DataFrame(students)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No students found")

# -------------------------
# Search Student
# -------------------------

st.header("Search Student By ID")

student_id = st.number_input(
    "Student ID",
    min_value=1,
    step=1
)

if st.button("Find Student"):
    response = requests.get(f"{BASE_URL}/{student_id}")

    if response.status_code == 200:
        st.json(response.json())
    else:
        st.error("Student not found")

# -------------------------
# Delete Student
# -------------------------

st.header("Delete Student")

delete_id = st.number_input(
    "Delete Student ID",
    min_value=1,
    step=1,
    key="delete"
)

if st.button("Delete Student"):
    response = requests.delete(f"{BASE_URL}/{delete_id}")

    if response.status_code in [200, 204]:
        st.success("Student Deleted")
    else:
        st.error("Delete Failed")