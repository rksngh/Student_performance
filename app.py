import streamlit as st
import pickle

# Load the trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("Student Performance Prediction")

study = st.slider("Study Hours", 0, 12)
attendance = st.slider("Attendance", 0, 100)
marks = st.slider("Previous Marks", 0, 100)
assignment = st.slider("Assignments", 0, 10)

if st.button("Predict"):
    prediction = model.predict([[study, attendance, marks, assignment]])
    st.success(f"Prediction: {prediction[0]}")