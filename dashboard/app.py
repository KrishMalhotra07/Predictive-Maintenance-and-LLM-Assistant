import streamlit as st
import requests

st.title("🔧 Predictive Maintenance Dashboard")

temp = st.number_input("Temperature", 0.0, 500.0, 100.0)
vibration = st.number_input("Vibration", 0.0, 50.0, 5.0)
pressure = st.number_input("Pressure", 0.0, 100.0, 20.0)
rpm = st.number_input("RPM", 0.0, 5000.0, 1200.0)

if st.button("Predict Failure"):
    response = requests.post("http://127.0.0.1:8000/predict",
                             json={"temp": temp, "vibration": vibration, "pressure": pressure, "rpm": rpm})
    st.write("Prediction:", response.json())

st.subheader("💬 Ask Assistant")
question = st.text_input("Ask a question about machine health:")

if st.button("Ask"):
    response = requests.post("http://127.0.0.1:8000/assistant",
                             json={"question": question})
    st.write("Assistant:", response.json())
