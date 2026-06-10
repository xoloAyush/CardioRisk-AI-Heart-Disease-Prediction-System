import streamlit as st
import pandas as pd
import joblib

# Load saved objects
model = joblib.load("KNN_heart.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

st.set_page_config(page_title="Heart Disease Predictor", layout="centered")

st.title("❤️ Heart Disease Prediction App")
st.write("Enter patient details to predict the risk of heart disease.")

# -----------------------------
# User Inputs
# -----------------------------
age = st.number_input("Age", min_value=1, max_value=120, value=40)
resting_bp = st.number_input("Resting Blood Pressure", min_value=50, max_value=250, value=140)
cholesterol = st.number_input("Cholesterol", min_value=0, max_value=600, value=200)
fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1])
max_hr = st.number_input("Max Heart Rate", min_value=60, max_value=220, value=150)
oldpeak = st.number_input("Oldpeak (ST Depression)", min_value=0.0, max_value=10.0, step=0.1)

sex = st.selectbox("Sex", ["Female", "Male"])
chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
exercise_angina = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

# -----------------------------
# Create input dictionary
# -----------------------------
input_data = dict.fromkeys(columns, 0)

input_data["Age"] = age
input_data["RestingBP"] = resting_bp
input_data["Cholesterol"] = cholesterol
input_data["FastingBS"] = fasting_bs
input_data["MaxHR"] = max_hr
input_data["Oldpeak"] = oldpeak

input_data["Sex_M"] = 1 if sex == "Male" else 0
input_data["ExerciseAngina_Y"] = 1 if exercise_angina == "Yes" else 0

# Chest pain encoding
if chest_pain != "ASY":
    input_data[f"ChestPainType_{chest_pain}"] = 1

# Resting ECG encoding
if resting_ecg != "LVH":
    input_data[f"RestingECG_{resting_ecg}"] = 1

# ST Slope encoding
if st_slope != "Down":
    input_data[f"ST_Slope_{st_slope}"] = 1

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict"):
    input_df = pd.DataFrame([input_data])
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)[0]

    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")

    st.subheader("Input Data")
    st.dataframe(input_df)
