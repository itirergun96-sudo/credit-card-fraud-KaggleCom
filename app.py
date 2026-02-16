import os
import streamlit as st
import pandas as pd
import joblib

# model yükle
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "fraud_random_forest.pkl")
model = joblib.load(model_path)

st.title("Credit Card Fraud Detection 💳")
st.write("Enter transaction features to predict fraud risk.")

# feature input (V1–V28 + Amount)
inputs = {}
for i in range(1, 29):
    inputs[f"V{i}"] = st.number_input(f"V{i}", value=0.0)

amount = st.number_input("Transaction Amount", value=0.0)

input_data = pd.DataFrame([{**inputs, "Amount": amount}])

if st.button("Predict Fraud"):
    prediction = model.predict(input_data)[0]
    result = "Fraudulent Transaction ⚠️" if prediction == 1 else "Normal Transaction ✅"
    st.success(result)
