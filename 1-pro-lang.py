import streamlit as st

st.title("PROGRAMMER")
st.subheader("This is to choose your favorite programming language")
lang = st.selectbox("Choose your favorite programming language: ",[
  " ","Java","C","C++","JavaScript","Python","Go","Rust"
])
if(lang != " "):
  st.success(f"Your favorite language is {lang}")