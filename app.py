import streamlit as st
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("climate_model.pkl","rb"))

st.title("🌍 Climate Change Prediction App")

st.write("Predict global temperature anomaly based on climate variables")

# User inputs
year = st.number_input("Year", min_value=1981, max_value=2100, value=2035)
co2 = st.number_input("CO₂ concentration (ppm)", value=450.0)
rainfall = st.number_input("Rainfall (mm/day)", value=2.0)
humidity = st.number_input("Humidity (%)", value=80.0)


st.markdown("""
<style>

/* Sky Background */
.stApp {
    background: linear-gradient(120deg, #80A8FF, #ADFAFF);
    background-attachment: fixed;
}

/* Cloud Container */
.clouds {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  overflow: hidden;
}

/* Individual Cloud Style */
.cloud {
  position: absolute;
  background: white;
  border-radius: 50px;
  opacity: 0.8;
}

/* Cloud shapes */
.cloud:before,
.cloud:after {
  content: '';
  position: absolute;
  background: white;
  border-radius: 50%;
}

/* Cloud 1 */
.cloud1 {
  width: 120px;
  height: 60px;
  top: 20%;
  left: -150px;
  animation: moveClouds 60s linear infinite;
}

.cloud1:before {
  width: 60px;
  height: 60px;
  top: -30px;
  left: 10px;
}

.cloud1:after {
  width: 80px;
  height: 80px;
  top: -40px;
  right: 10px;
}

/* Cloud 2 */
.cloud2 {
  width: 150px;
  height: 70px;
  top: 40%;
  left: -200px;
  animation: moveClouds 90s linear infinite;
}

.cloud2:before {
  width: 70px;
  height: 70px;
  top: -35px;
  left: 20px;
}

.cloud2:after {
  width: 90px;
  height: 90px;
  top: -45px;
  right: 15px;
}

/* Cloud 3 */
.cloud3 {
  width: 100px;
  height: 50px;
  top: 65%;
  left: -120px;
  animation: moveClouds 75s linear infinite;
}

.cloud3:before {
  width: 50px;
  height: 50px;
  top: -25px;
  left: 10px;
}

.cloud3:after {
  width: 70px;
  height: 70px;
  top: -35px;
  right: 10px;
}

/* Cloud Movement Animation */
@keyframes moveClouds {
  from {
    transform: translateX(0);
  }
  to {
    transform: translateX(120vw);
  }
}

/* Title styling */
h1 {
    color: #ff6f61;
    text-align: center;
}

/* Button styling */
div.stButton > button {
    background-color: #ff9a9e;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 20px;
}

div.stButton > button:hover {
    background-color: #ff6a88;
}

</style>

<div class="clouds">
  <div class="cloud cloud1"></div>
  <div class="cloud cloud2"></div>
  <div class="cloud cloud3"></div>
</div>

""", unsafe_allow_html=True)


# Prediction button
if st.button("Predict Temperature Anomaly"):

    data = pd.DataFrame({
        'Year':[year],
        'CO2':[co2],
        'Rainfall':[rainfall],
        'Humidity':[humidity]
    })

    prediction = model.predict(data)

    st.success(f"Predicted Temperature Anomaly: {prediction[0]:.2f} °C")
