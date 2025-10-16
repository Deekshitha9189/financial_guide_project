import streamlit as st
import requests

# ----- Page Configuration -----
st.set_page_config(page_title="Financial Guide", page_icon="💰", layout="wide")

# ----- Background Image -----
page_bg_img = """
<style>
body {
background-image: url("https://images.unsplash.com/photo-1591696205602-3b9f6c7f8b62?auto=format&fit=crop&w=1950&q=80");
background-size: cover;
background-attachment: fixed;
}
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)

# ----- Header / Hero Section -----
st.markdown("<h1 style='text-align:center; color:white;'>💰 Financial Guide to Assist Family Needs</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center; color:white;'>Manage your money smartly and predict savings goals</h3>", unsafe_allow_html=True)
st.markdown("---")  # Divider line

# ----- Input Section -----
st.header("Enter Your Family Expenses")
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Monthly Income", min_value=0, value=50000)
    rent = st.number_input("Rent / Housing", min_value=0, value=12000)
    groceries = st.number_input("Groceries", min_value=0, value=8000)

with col2:
    transport = st.number_input("Transport", min_value=0, value=3000)
    education = st.number_input("Education", min_value=0, value=5000)
    entertainment = st.number_input("Entertainment", min_value=0, value=2000)

# ----- Prediction Button -----
if st.button("Predict Savings Goal"):
    payload = {
        "income": income,
        "rent": rent,
        "groceries": groceries,
        "transport": transport,
        "education": education,
        "entertainment": entertainment
    }
    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        if response.status_code == 200:
            st.success(f"💡 Predicted Savings: ₹{response.json()['predicted_savings']}")
        else:
            st.error("❌ Backend not responding. Check if backend is running.")
    except:
        st.error("❌ Could not connect to backend. Make sure uvicorn server is running.")

# ----- Footer -----
st.markdown("---")
st.markdown("<p style='text-align:center; color:white;'>© 2025 Financial Guide App. All rights reserved.</p>", unsafe_allow_html=True)
