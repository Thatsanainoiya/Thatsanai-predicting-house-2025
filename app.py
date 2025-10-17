import streamlit as st
import pickle
import pandas as pd
st.title("🏠 House Price Prediction")

# โหลดโมเดล
model = pickle.load(open("kchouse_model.pkl", "rb"))

# ป้อนข้อมูลจากผู้ใช้
sqft_living = st.number_input("Living area (sqft)")
bedrooms = st.number_input("Number of bedrooms")
bathrooms = st.number_input("Number of bathrooms")

if st.button("Predict"):
    pred = model.predict([[sqft_living, bedrooms, bathrooms]])
    st.success(f"Estimated price: ${pred[0]:,.2f}")