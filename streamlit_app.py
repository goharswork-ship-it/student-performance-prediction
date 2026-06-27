import streamlit as st
import pandas as pd
import joblib

model = joblib.load("models/student_pass_predictor.pkl")

st.title("Student Performance Prediction")
st.write("Enter student details to predict whether the student will pass or fail.")

gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", min_value=10, max_value=30, value=18)
study_hours = st.number_input("Study Hours Per Week", min_value=0, max_value=60, value=10)
attendance = st.number_input("Attendance Rate (%)", min_value=0.0, max_value=100.0, value=75.0)
parent_education = st.selectbox("Parent Education", ["High School", "Bachelor", "Master"])
internet_access = st.selectbox("Internet Access", ["Yes", "No"])
extracurricular = st.selectbox("Extracurricular Activities", ["Yes", "No"])
previous_score = st.number_input("Previous Score", min_value=0, max_value=100, value=70)

gender_map = {"Female": 0, "Male": 1}
parent_map = {"Bachelor": 0, "High School": 1, "Master": 2}
yes_no_map = {"No": 0, "Yes": 1}

if st.button("Predict"):
    input_data = pd.DataFrame([{
        "gender": gender_map[gender],
        "age": age,
        "study_hours_per_week": study_hours,
        "attendance_rate": attendance,
        "parent_education": parent_map[parent_education],
        "internet_access": yes_no_map[internet_access],
        "extracurricular": yes_no_map[extracurricular],
        "previous_score": previous_score
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("Prediction: Student is likely to PASS")
    else:
        st.error("Prediction: Student is likely to FAIL")