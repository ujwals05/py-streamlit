import streamlit as st
from datetime import date

today = date.today()   

st.title("Calculate your age:")

DOB = st.date_input("Enter your Date of Birth", value=today)

if DOB != today:  # Only calculate if user changes the date
    age = today.year - DOB.year - ((today.month, today.day) < (DOB.month, DOB.day))
    st.success(f"Your age is {age}")
else:
    st.info("Please select your Date of Birth.")
