import streamlit as st
import pickle

st.title("🏠 Home Price Prediction (Linear Regression)")

# Load trained model
model = pickle.load(open("model.sav", "rb"))

# User input
area = st.number_input(
    "Enter House Area (sq.ft)",
    min_value=100,
    max_value=10000,
    step=50
)

# Prediction
if st.button("Predict Price"):
    price = model.predict([[area]])
    st.success(f"Estimated House Price: ₹ {price[0]:,.2f}")
