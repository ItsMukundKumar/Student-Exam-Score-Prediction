import streamlit as st
import pandas as pd
import joblib

# Page config
st.set_page_config(page_title="Exam Score Predictor", page_icon="📊", layout="centered")

# Load model and encoders
model = joblib.load("xgboost_model.pkl")
encoders = joblib.load("encoder.pkl")

st.title("📊 Exam Score Prediction")
st.write("Predict a student's exam score using study habits and environment factors.")

st.divider()

# Inputs
study_hours = st.slider("Study Hours per Day", 0, 15, 5)
class_attendance = st.slider("Class Attendance (%)", 0, 100, 75)
sleep_hours = st.slider("Sleep Hours per Day", 0, 12, 7)

sleep_quality = st.selectbox(
    "Sleep Quality",
    encoders["sleep_quality"].classes_
)

study_method = st.selectbox(
    "Study Method",
    encoders["study_method"].classes_
)

facility_rating = st.selectbox(
    "Facility Rating",
    encoders["facility_rating"].classes_
)

st.divider()

# Predict
if st.button("Predict Exam Score"):

    input_data = pd.DataFrame({
        "study_hours":[study_hours],
        "class_attendance":[class_attendance],
        "sleep_hours":[sleep_hours],
        "sleep_quality":[sleep_quality],
        "study_method":[study_method],
        "facility_rating":[facility_rating]
    })

    # Apply same encoding as training
    for col in ["sleep_quality","study_method","facility_rating"]:
        input_data[col] = encoders[col].transform(input_data[col])

    prediction = model.predict(input_data)

    st.success(f"Predicted Exam Score: **{prediction[0]:.2f}**")