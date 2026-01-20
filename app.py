import streamlit as st
import pickle
import numpy as np

st.set_page_config(
    page_title="Salary Prediction App",
    layout="centered"
)

st.title("💼 Salary Prediction App")
st.write("Fill the details below to predict salary")

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Inputs
experience = st.number_input(
    "Years of Experience",
    min_value=0.0,
    max_value=50.0,
    step=0.5
)

age = st.number_input(
    "Age",
    min_value=18,
    max_value=70,
    step=1
)

educatelevel = st.selectbox(
    "Education Level",
    options=[0, 1, 2, 3],
    format_func=lambda x: {
        0: "High School",
        1: "Diploma",
        2: "Bachelor",
        3: "Master"
    }[x]
)

# Predict
if st.button("Predict Salary"):
    input_data = np.array([[experience, educatelevel, age]])
    prediction = model.predict(input_data)
    st.success(f"Predicted Salary: ${prediction[0]:,.2f}")
