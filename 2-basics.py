import streamlit as st

st.title("Basics of streamlit")
st.subheader("This is to get to know the basics of the streamlit application")

checkbox = st.checkbox("Want happiness")
if(checkbox):
  st.success("Congrats your happy in your life")

radio = st.radio("Pick you cofffee base: ",[
  'Water','Milk','Almond milk','Special milk'
])
if(radio):
  st.write(f"Your codee base is {radio}")

selectbox = st.selectbox("Choose your flavour :",[
  " ","Chocolate","Hazelnut","Blueberry","Rasberry"
])
if(selectbox != " "):
  st.write(f"You have choosen {selectbox}")

slider = st.slider("Rate your self",0,10)
if(slider):
  st.success(f"You rated yourself as {slider}")

numberInput = st.number_input("Enter your cgpa :",min_value=0,max_value=10)
textInput = st.text_input("Enter your name :")