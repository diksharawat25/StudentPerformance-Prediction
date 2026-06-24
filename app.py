import streamlit as st
import pandas as pd
import pickle

# Load Model
with open("student_model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓"
)

st.title("🎓 Student Performance Prediction System")
st.write("Enter student details to predict the final grade.")

# Inputs
studytime = st.slider(
    "Study Time (1-4)",
    min_value=1,
    max_value=4,
    value=2
)

failures = st.number_input(
    "Number of Past Failures",
    min_value=0,
    max_value=10,
    value=0
)

absences = st.number_input(
    "Number of Absences",
    min_value=0,
    value=0
)

g1 = st.number_input(
    "G1 Grade (out of 20)",
    min_value=0,
    max_value=20,
    value=10
)

g2 = st.number_input(
    "G2 Grade (out of 20)",
    min_value=0,
    max_value=20,
    value=10
)

# Prediction Button
if st.button("Predict Final Grade"):

    input_data = pd.DataFrame({
        "studytime": [studytime],
        "failures": [failures],
        "absences": [absences],
        "G1": [g1],
        "G2": [g2]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Final Grade: {prediction[0]:.2f}"
    )
    
    if prediction >= 16:
        st.success("Excellent Performance 🌟")   
    elif prediction >= 10:
            st.info("Average Performance 👍")
    else:
            st.warning("Needs Improvement 📚")